# -*- coding: utf-8 -*-
"""
ELV & Networking Learning Hub (Desktop App) - Full Component Edition
تطبيق سطح مكتب تعليمي شامل بالصور وشرح كل قطعة ووظيفتها داخل كل نظام.
يعمل مباشرة على الكمبيوتر (Windows / Mac) بدون متصفح وبدون إنترنت.
"""

import os
import tkinter as tk
from tkinter import ttk

SYSTEMS_DATA = [
    {
        "id": "cctv",
        "title": "1. نظام كاميرات المراقبة (IP CCTV)",
        "image_hint": "cctv_diagram.png",
        "overview": "نظام مراقبة مرئية رقمي ينقل الفيديو عالي الدقة عبر كابلات الشبكة (IP) مع تزويد الكاميرات بالكهرباء من نفس الكابل (PoE+)، ثم يسجّل الفيديو ويعرضه في غرفة التحكم.",
        "components": [
            ("كاميرا قبة داخلية (Dome IP Camera)", "تُركّب في الأسقف الداخلية؛ تصميمها مقاوم للتخريب (IK10) وزاوية رؤيتها واسعة لتغطية المكاتب والممرات."),
            ("كاميرا خارجية (Bullet IP Camera)", "تُركّب على الجدران أو الأعمدة بالخارج؛ مقاومة للعوامل الجوية (IP67) ومزودة بإضاءة ليلية (IR أو ColorVu) لمسافات أطول."),
            ("عدسة متغيرة البعد البؤري (Motorized Varifocal Lens)", "تسمح بتقريب وتبعيد الصورة (Zoom) وضبط التركيز (Focus) عن بُعد من البرنامج (مثلاً 2.7–13.5mm)."),
            ("سويتش الشبكة (PoE+ Switch)", "يجمع كابلات الكاميرات وينقل البيانات ويمد كل كاميرا بالطاقة الكهربائية عبر نفس كابل Cat6A."),
            ("جهاز التسجيل الشبكي (NVR) / خادم VMS", "العقل الذي يستقبل بث الكاميرات، يدير الصلاحيات والبحث الذكي (AcuSense / Milestone XProtect)، ويسجل الفيديو."),
            ("هارد المراقبة (Surveillance HDD)", "مصمم للعمل المتواصل 24/7 وللكتابة المستمرة بدون فقدان إطارات (مثل Western Digital Purple)."),
            ("محطة المراقبة والشاشات (Workstation & Monitors)", "جهاز كمبيوتر مخصص لعرض البث المباشر ومراجعة التسجيلات في غرفة الأمن."),
            ("كابلات Cat6A وموصلات RJ45", "تنقل الإشارة الرقمية والطاقة من كل كاميرا إلى السويتش داخل الراك (بحد أقصى 90 متر للرابط الأفقي)."),
        ],
        "boq_tip": "احسب سعة الهاردات بدقة: عدد الكاميرات × معدل البت (Bitrate) × عدد أيام التسجيل المطلوبة + تأكد من قدرة الـ PoE Budget للسويتش.",
        "brands": "Hikvision • Bosch • Hanwha • Milestone • Western Digital",
        "color": "#2563eb",
    },
    {
        "id": "networking",
        "title": "2. نظام الشبكات النشطة (Active Networking)",
        "image_hint": "networking_diagram.png",
        "overview": "نظام نقل البيانات وتوزيع الإنترنت داخل المبنى بسرعة وأمان مع ربط جميع الأجهزة السلكية (PCs, IP Phones) واللاسلكية (Wi-Fi).",
        "components": [
            ("مدخل الإنترنت (ISP Fiber Link / Modem)", "خط الفايبر القادم من مزود الخدمة، وهو بوابة ربط المبنى بالإنترنت الخارجي."),
            ("جدار الحماية (Firewall)", "يحمي الشبكة من الاختراقات والفيروسات، ويدير سياسات الإنترنت، الـ VPN، وفصل الشبكات (VLANs)."),
            ("السويتش الرئيسي (Core Switch)", "القلب النابض للشبكة؛ يجمع كل السويتشات الفرعية في الأدوار عبر روابط فايبر عالية السرعة (10G/40G)."),
            ("سويتشات الوصول (Access PoE+ Switches)", "توصل مباشرة بمخارج المكاتب، الهواتف الشبكية (IP Phones)، ونقاط الواي فاي وتمد الأجهزة المتوافقة بالكهرباء."),
            ("وحدات الفايبر (SFP / SFP+ Transceivers)", "قطع صغيرة تركب في منافذ السويتش لتحويل الإشارة الكهربائية إلى ضوئية للربط بكابلات الفايبر بين الراكات."),
            ("نقاط الوصول اللاسلكية (Wireless Access Points)", "تُركّب في الأسقف لتغطية المبنى بشبكة Wi-Fi موحدة وسريعة مع دعم التجوال السلس (Roaming)."),
            ("وحدة التحكم بالواي فاي (WLC / Cloud Controller)", "تُستخدم لإدارة ومراقبة جميع نقاط الواي فاي وتحديثها من شاشة واحدة."),
        ],
        "boq_tip": "تأكد من توافق وحدات SFP/SFP+ مع نوع الفايبر (Single-Mode أو Multi-Mode)، واحسب عدد المنافذ الاحتياطية (20% Spare Ports).",
        "brands": "Cisco • Huawei • Juniper • Aruba",
        "color": "#0d9488",
    },
    {
        "id": "passive",
        "title": "3. البنية التحتية والكابلات (Passive Cabling)",
        "image_hint": "passive_diagram.png",
        "overview": "العمود الفقري الفيزيائي الذي يجمع كل الكابلات النحاسية والفايبر داخل المبنى بطريقة منظمة وقابلة للاختبار والصيانة لسنوات طويلة.",
        "components": [
            ("الراك (42U / 24U Server Rack)", "خزانة معدنية قياسية (19 بوصة) لتجميع وتبريد وحماية السويتشات، الباتش بانل، أجهزة التسجيل، والـ UPS."),
            ("وحدة توزيع الطاقة (PDU)", "مشترك كهربائي احترافي يركب داخل الراك لتوزيع الكهرباء من الـ UPS على جميع الأجهزة بأمان."),
            ("باتش بانل الفايبر (ODF / Fiber Patch Panel)", "صندوق لتجميع ولحام (Splicing) نهايات كابلات الفايبر القادمة بين الأدوار والمباني."),
            ("الباتش بانل النحاسي (Cat6A Patch Panel)", "تُجمّع عليه أطراف كابلات الشبكة القادمة من المكاتب قبل توصيلها بالسويتشات عبر كابلات قصيرة."),
            ("منظم الكابلات (Cable Manager)", "مسارات بلاستيكية أو معدنية بين الباتش بانل والسويتش لتنظيم كابلات الباتش ومنع التكدس."),
            ("كابلات الباتش (Patch Cords)", "كابلات قصيرة جاهزة من المصنع للربط بين الباتش بانل والسويتش، أو بين المخرج الجداري والكمبيوتر."),
            ("مسارات الكابلات (Cable Trays & Conduits)", "حوامل معدنية أو مواسير في الأسقف والممرات لحمل وحماية الكابلات من التلف أو التداخل."),
            ("المخارج الجدارية (Data Outlets / Faceplates & Keystones)", "النقطة النهائية في الحائط أو الأرضية التي يصل إليها المستخدم أو الجهاز."),
        ],
        "boq_tip": "أضف نسبة هالك (Waste/Slack) للكابلات بين 10% و15%، وافصل بند اختبارات Fluke (للنحاس) وOTDR (للفايبر) كمتطلب أساسي للاستلام.",
        "brands": "R&M • Nexans • Panduit",
        "color": "#059669",
    },
    {
        "id": "pa",
        "title": "4. نظام النداء العام والصوتيات (Public Address - PA)",
        "image_hint": "pa_diagram.png",
        "overview": "نظام لبث التنبيهات الصوتية، الإعلانات الداخلية، والموسيقى الخلفية، مع إمكانية ربطه بنظام إنذار الحريق لإخلاء المبنى في الطوارئ.",
        "components": [
            ("ميكروفون النداء (Paging Microphone)", "يوضع في الاستقبال أو غرفة الأمن؛ يتيح اختيار المنطقة (Zone) المطلوب التحدث إليها وإطلاق النداء."),
            ("وحدة التحكم والمكسر (Audio Matrix Mixer)", "تستقبل جميع مصادر الصوت (الميكروفون، الموسيقى، رسائل الطوارئ) وتوزعها على المناطق المختلفة."),
            ("مضخم الصوت (Power Amplifier)", "يرفع قوة الإشارة الصوتية لتشغيل عدد كبير من السماعات عبر خط 100V دون فقدان في جودة الصوت."),
            ("سماعات السقف (Ceiling Speakers)", "تُركّب في الأسقف المستعارة داخل المكاتب والممرات لتوزيع صوت متجانس ومريح."),
            ("سماعات الجدار والصندوقية (Wall-Mount Speakers)", "تُستخدم في القاعات أو الأماكن التي لا تحتوي على سقف مستعار."),
            ("سماعات الهورن (Horn Speakers)", "سماعات قوية مقاومة للماء والغبار تُركّب في الجراجات، المخازن، والساحات الخارجية للنداءات الواضحة."),
            ("كابلات الصوت (Fire-Resistant Speaker Cables)", "كابلات نحاسية مخصصة لنقل الصوت (يفضل مقاومتها للحريق في أنظمة الإخلاء الصوتي)."),
        ],
        "boq_tip": "احسب إجمالي الواط لجميع السماعات في كل منطقة، واختر مضخم صوت بقدرة أعلى بنسبة 20% إلى 25% كهامش أمان (Headroom).",
        "brands": "FBT • PASO • Bosch",
        "color": "#d97706",
    },
    {
        "id": "ups",
        "title": "5. نظام الطاقة الاحتياطية (On-Line UPS)",
        "image_hint": "ups_diagram.png",
        "overview": "نظام يوفر طاقة كهربائية نقية ومستقرة تماماً للأجهزة الحساسة (الراكات، السويتشات، NVR، السيرفرات) بدون أي لحظة انقطاع عند سقوط الكهرباء.",
        "components": [
            ("مفتاح الدخول والباي باس (Input Breaker & Bypass)", "يحمي الـ UPS عند زيادة التيار ويسمح بتمرير الكهرباء مباشرة للأحمال أثناء الصيانة."),
            ("المقوّم (Rectifier - AC to DC)", "يحوّل التيار المتردد القادم من الكهرباء العمومية إلى تيار مستمر لشحن البطاريات وتغذية العاكس."),
            ("العاكس (Inverter - DC to AC)", "يعيد تحويل التيار المستمر إلى تيار متردد نقي (Pure Sine Wave) خالٍ من التذبذب أو الضوضاء."),
            ("بنك البطاريات (Battery Bank)", "يخزن الطاقة لتشغيل الأجهزة طوال فترة انقطاع الكهرباء العمومية (Runtime)."),
            ("كارت الشبكة (SNMP Network Card)", "يتيح مراقبة حالة الـ UPS، نسبة شحن البطاريات، والحمل عن بُعد مع إرسال تنبيهات فورية عند أي عطل."),
            ("شاشة التحكم (LCD Display Panel)", "تعرض قراءات الجهد، الحمل، درجة الحرارة، والوقت المتبقي على البطاريات مباشرة."),
        ],
        "boq_tip": "حدد مدة التشغيل المطلوبة (Backup Time) وإجمالي الأحمال بالـ Watt / VA بدقة، لأن سعة البطاريات هي العامل الأكبر في السعر.",
        "brands": "APC • Eaton • Vertiv",
        "color": "#4f46e5",
    },
]


class ELVLearningApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ELV & Networking Learning Hub - دليل الأنظمة ومكوناتها")
        self.geometry("1180x760")
        self.minsize(960, 620)
        self.configure(bg="#f1f5f9")

        self.photo_refs = {}
        self.current_idx = 0

        self._build_header()
        self._build_body()
        self.show_system(0)

    def _build_header(self):
        hdr = tk.Frame(self, bg="#0f172a", padx=18, pady=12)
        hdr.pack(fill="x")
        tk.Label(hdr, text="ELV & Networking Learning Hub", fg="white", bg="#0f172a",
                 font=("Segoe UI", 14, "bold")).pack(side="left")
        tk.Label(hdr, text="دليل تعليمي تفاعلي بالصور وشرح كل قطعة ووظيفتها",
                 fg="#cbd5e1", bg="#0f172a", font=("Segoe UI", 10)).pack(side="right")

    def _build_body(self):
        main = tk.Frame(self, bg="#f1f5f9")
        main.pack(fill="both", expand=True, padx=12, pady=12)

        # Sidebar
        sidebar = tk.Frame(main, bg="white", width=250, bd=1, relief="solid")
        sidebar.pack(side="left", fill="y", padx=(0, 12))
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="الأنظمة الخمسة", bg="#e2e8f0", fg="#0f172a",
                 font=("Segoe UI", 10, "bold"), pady=10).pack(fill="x")

        self.nav_buttons = []
        for idx, sys in enumerate(SYSTEMS_DATA):
            btn = tk.Button(
                sidebar, text=sys["title"], anchor="w", justify="left", wraplength=220,
                bg="white", fg="#1e293b", relief="flat", padx=12, pady=10,
                font=("Segoe UI", 9, "bold"), cursor="hand2",
                command=lambda i=idx: self.show_system(i)
            )
            btn.pack(fill="x", pady=1)
            self.nav_buttons.append(btn)

        # Content area
        content = tk.Frame(main, bg="white", bd=1, relief="solid", padx=18, pady=14)
        content.pack(side="right", fill="both", expand=True)

        self.lbl_title = tk.Label(content, text="", bg="white", fg="#0f172a",
                                  font=("Segoe UI", 15, "bold"), anchor="w")
        self.lbl_title.pack(fill="x", pady=(0, 4))

        self.lbl_overview = tk.Label(content, text="", bg="white", fg="#334155",
                                     font=("Segoe UI", 9), justify="left", wraplength=820, anchor="w")
        self.lbl_overview.pack(fill="x", pady=(0, 8))

        # Image / Diagram panel
        self.img_frame = tk.Frame(content, bg="#f8fafc", bd=1, relief="solid", height=210)
        self.img_frame.pack(fill="x", pady=(0, 10))
        self.img_frame.pack_propagate(False)

        self.lbl_img = tk.Label(self.img_frame, text="", bg="#f8fafc", fg="#64748b",
                                font=("Segoe UI", 9))
        self.lbl_img.pack(expand=True, fill="both")

        # Components Table (Treeview)
        tk.Label(content, text="شرح كل قطعة ووظيفتها:", bg="white", fg="#0f172a",
                 font=("Segoe UI", 10, "bold"), anchor="w").pack(fill="x", pady=(0, 4))

        tbl_frame = tk.Frame(content, bg="white")
        tbl_frame.pack(fill="both", expand=True, pady=(0, 8))

        self.comp_tree = ttk.Treeview(tbl_frame, columns=("part", "role"), show="headings", height=8)
        self.comp_tree.heading("part", text="القطعة / المكون")
        self.comp_tree.heading("role", text="وظيفتها داخل النظام")
        self.comp_tree.column("part", width=260, anchor="w")
        self.comp_tree.column("role", width=540, anchor="w")

        vsb = ttk.Scrollbar(tbl_frame, orient="vertical", command=self.comp_tree.yview)
        self.comp_tree.configure(yscrollcommand=vsb.set)
        self.comp_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        # BOQ Tip box
        self.lbl_tip = tk.Label(content, text="", bg="#fef3c7", fg="#92400e",
                                font=("Segoe UI", 9, "bold"), justify="left", wraplength=820,
                                anchor="w", padx=12, pady=7, relief="solid", bd=1)
        self.lbl_tip.pack(fill="x", pady=(0, 6))

        # Brands + Nav Footer
        footer = tk.Frame(content, bg="white")
        footer.pack(fill="x", side="bottom", pady=(4, 0))
        self.lbl_brands = tk.Label(footer, text="", bg="white", fg="#475569",
                                   font=("Segoe UI", 9, "italic"), anchor="w")
        self.lbl_brands.pack(side="top", fill="x", pady=(0, 6))
        ttk.Button(footer, text="◀ النظام السابق", command=self.prev_system).pack(side="left")
        ttk.Button(footer, text="النظام التالي ▶", command=self.next_system).pack(side="right")

    def show_system(self, idx):
        self.current_idx = idx
        sys = SYSTEMS_DATA[idx]

        for i, btn in enumerate(self.nav_buttons):
            if i == idx:
                btn.config(bg=sys["color"], fg="white")
            else:
                btn.config(bg="white", fg="#1e293b")

        self.lbl_title.config(text=sys["title"], fg=sys["color"])
        self.lbl_overview.config(text=sys["overview"])

        # Try loading local PNG/GIF if user placed image next to script
        img_path = sys["image_hint"]
        loaded = False
        for ext_path in (img_path, img_path.replace(".png", ".jpg")):
            if os.path.exists(ext_path):
                try:
                    if ext_path not in self.photo_refs:
                        self.photo_refs[ext_path] = tk.PhotoImage(file=ext_path)
                    self.lbl_img.config(image=self.photo_refs[ext_path], text="")
                    loaded = True
                    break
                except Exception:
                    pass
        if not loaded:
            self.lbl_img.config(
                image="",
                text=f"[ مخطط {sys['title']} ]\nلعرض الصورة داخل البرنامج، احفظها بجانب الملف باسم:\n{sys['image_hint']}"
            )

        self.comp_tree.delete(*self.comp_tree.get_children())
        for part, role in sys["components"]:
            self.comp_tree.insert("", "end", values=(part, role))

        self.lbl_tip.config(text=f"💡 نصيحة تسعير (BOQ): {sys['boq_tip']}")
        self.lbl_brands.config(text=f"أشهر الماركات: {sys['brands']}")

    def prev_system(self):
        self.show_system((self.current_idx - 1) % len(SYSTEMS_DATA))

    def next_system(self):
        self.show_system((self.current_idx + 1) % len(SYSTEMS_DATA))


if __name__ == "__main__":
    app = ELVLearningApp()
    app.mainloop()
