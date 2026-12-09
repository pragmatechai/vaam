from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
from core.models import TeamMember
import os


TEAM_DATA = [
    {
        'order': 1,
        'photo': 'araz_mammadov.jpg',
        'facebook': '',
        'linkedin': '',
        'twitter': '',
        'name_en': 'Araz Mammadov',
        'name_ru': 'Арас Маммадов',
        'name_tr': 'Araz Mammadov',
        'name_ar': 'أراز ممدوف',
        'position_en': 'Chief Executive Officer (CEO)',
        'position_ru': 'Генеральный директор (CEO)',
        'position_tr': 'Genel Müdür (CEO)',
        'position_ar': 'الرئيس التنفيذي (CEO)',
        'bio_en': (
            'Araz Mammadov is the CEO of VAAM Import and Export Trading Co., LTD '
            'with over 10 years of experience in international trade and industrial '
            'equipment supply. He specializes in building global supplier networks '
            'and managing large-scale procurement projects across Asia and CIS markets.'
        ),
        'bio_ru': (
            'Арас Маммадов — генеральный директор VAAM Import and Export Trading Co., LTD '
            'с более чем 10-летним опытом в международной торговле и поставках промышленного '
            'оборудования. Он специализируется на построении глобальных сетей поставщиков '
            'и управлении крупными проектами закупок на рынках Азии и СНГ.'
        ),
        'bio_tr': (
            'Araz Mammadov, VAAM İthalat ve İhracat Ticaret A.Ş.\'nin CEO\'sudur ve '
            'uluslararası ticaret ile endüstriyel ekipman tedariği alanında 10 yılı aşkın '
            'deneyime sahiptir. Asya ve BDT pazarlarında küresel tedarikçi ağları kurma '
            've büyük ölçekli tedarik projelerini yönetme konusunda uzmanlaşmıştır.'
        ),
        'bio_ar': (
            'أراز ممدوف هو الرئيس التنفيذي لشركة VAAM للاستيراد والتصدير التجارية، '
            'ولديه أكثر من 10 سنوات من الخبرة في التجارة الدولية وتوريد المعدات الصناعية. '
            'يتخصص في بناء شبكات موردين عالمية وإدارة مشاريع المشتريات الكبيرة '
            'في أسواق آسيا ورابطة الدول المستقلة.'
        ),
    },
    {
        'order': 2,
        'photo': 'luo_xiaoyan.jpg',
        'facebook': '',
        'linkedin': '',
        'twitter': '',
        'name_en': 'Luo Xiaoyan',
        'name_ru': 'Луо Сяоянь',
        'name_tr': 'Luo Xiaoyan',
        'name_ar': 'لو شياويان',
        'position_en': 'Sales Manager',
        'position_ru': 'Менеджер по продажам',
        'position_tr': 'Satış Müdürü',
        'position_ar': 'مدير المبيعات',
        'bio_en': (
            'Luo Xiaoyan is responsible for international sales operations and client '
            'relations in the Asian market. She specializes in B2B negotiations and '
            'building long-term partnerships with global clients.'
        ),
        'bio_ru': (
            'Луо Сяоянь отвечает за международные продажи и работу с клиентами на '
            'азиатском рынке. Она специализируется на переговорах в сфере B2B и '
            'построении долгосрочных партнёрских отношений с международными клиентами.'
        ),
        'bio_tr': (
            'Luo Xiaoyan, Asya pazarında uluslararası satış operasyonlarından ve müşteri '
            'ilişkilerinden sorumludur. B2B müzakerelerinde ve küresel müşterilerle '
            'uzun vadeli ortaklıklar kurmada uzmanlaşmıştır.'
        ),
        'bio_ar': (
            'لو شياويان مسؤولة عن عمليات المبيعات الدولية وعلاقات العملاء في السوق الآسيوية. '
            'تتخصص في مفاوضات B2B وبناء شراكات طويلة الأمد مع العملاء العالميين.'
        ),
    },
    {
        'order': 3,
        'photo': 'mao_yanhong.jpg',
        'facebook': '',
        'linkedin': '',
        'twitter': '',
        'name_en': 'Mao Yanhong',
        'name_ru': 'Мао Яньхун',
        'name_tr': 'Mao Yanhong',
        'name_ar': 'ماو يانهونغ',
        'position_en': 'Procurement Specialist',
        'position_ru': 'Специалист по закупкам',
        'position_tr': 'Satın Alma Uzmanı',
        'position_ar': 'أخصائية المشتريات',
        'bio_en': (
            'Mao Yanhong manages supplier sourcing and purchasing operations. She ensures '
            'product quality, competitive pricing, and efficient supply chain coordination '
            'with manufacturing partners.'
        ),
        'bio_ru': (
            'Мао Яньхун управляет поиском поставщиков и закупочными операциями. Она '
            'обеспечивает качество продукции, конкурентные цены и эффективную координацию '
            'цепочки поставок с производственными партнёрами.'
        ),
        'bio_tr': (
            'Mao Yanhong, tedarikçi araştırması ve satın alma operasyonlarını yönetmektedir. '
            'Ürün kalitesini, rekabetçi fiyatlandırmayı ve üretim ortaklarıyla verimli '
            'tedarik zinciri koordinasyonunu sağlamaktadır.'
        ),
        'bio_ar': (
            'ماو يانهونغ تدير عمليات البحث عن الموردين والمشتريات. تضمن جودة المنتجات '
            'والتسعير التنافسي والتنسيق الفعال لسلسلة التوريد مع شركاء التصنيع.'
        ),
    },
    {
        'order': 4,
        'photo': 'hao_liu.jpg',
        'facebook': '',
        'linkedin': '',
        'twitter': '',
        'name_en': 'Hao Liu',
        'name_ru': 'Хао Лю',
        'name_tr': 'Hao Liu',
        'name_ar': 'هاو ليو',
        'position_en': 'Logistics Manager',
        'position_ru': 'Менеджер по логистике',
        'position_tr': 'Lojistik Müdürü',
        'position_ar': 'مدير اللوجستيات',
        'bio_en': (
            'Hao Liu oversees shipment planning and international logistics. He ensures '
            'timely delivery and smooth transportation processes across multiple countries.'
        ),
        'bio_ru': (
            'Хао Лю контролирует планирование отправок и международную логистику. Он '
            'обеспечивает своевременную доставку и бесперебойные транспортные процессы '
            'во многих странах.'
        ),
        'bio_tr': (
            'Hao Liu, sevkiyat planlaması ve uluslararası lojistiği denetlemektedir. '
            'Birden fazla ülkede zamanında teslimat ve sorunsuz nakliye süreçlerini '
            'sağlamaktadır.'
        ),
        'bio_ar': (
            'هاو ليو يشرف على تخطيط الشحنات واللوجستيات الدولية. يضمن التسليم في '
            'الوقت المناسب وسلاسة عمليات النقل عبر دول متعددة.'
        ),
    },
]


class Command(BaseCommand):
    help = 'Seed team members with multilingual data and photos'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Delete all existing team members before seeding',
        )

    def handle(self, *args, **options):
        if options['clear']:
            deleted, _ = TeamMember.objects.all().delete()
            self.stdout.write(self.style.WARNING(f'Deleted {deleted} existing team members.'))

        media_team_dir = os.path.join(settings.MEDIA_ROOT, 'team')

        for data in TEAM_DATA:
            member, created = TeamMember.objects.update_or_create(
                order=data['order'],
                defaults={
                    'name_en': data['name_en'],
                    'name_ru': data['name_ru'],
                    'name_tr': data['name_tr'],
                    'name_ar': data['name_ar'],
                    'position_en': data['position_en'],
                    'position_ru': data['position_ru'],
                    'position_tr': data['position_tr'],
                    'position_ar': data['position_ar'],
                    'bio_en': data['bio_en'],
                    'bio_ru': data['bio_ru'],
                    'bio_tr': data['bio_tr'],
                    'bio_ar': data['bio_ar'],
                    'facebook': data['facebook'],
                    'linkedin': data['linkedin'],
                    'twitter': data['twitter'],
                    'is_active': True,
                },
            )

            photo_path = os.path.join(media_team_dir, data['photo'])
            if os.path.exists(photo_path):
                with open(photo_path, 'rb') as f:
                    member.photo.save(data['photo'], File(f), save=True)

            action = 'Created' if created else 'Updated'
            self.stdout.write(self.style.SUCCESS(
                f'{action}: {data["name_en"]} ({data["position_en"]})'
            ))

        self.stdout.write(self.style.SUCCESS('Team seeding complete.'))
