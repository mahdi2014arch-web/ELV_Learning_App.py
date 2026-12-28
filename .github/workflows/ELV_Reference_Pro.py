# -*- coding: utf-8 -*-
"""
ELV & Networking Engineering Reference Pro (Built-in Visual Diagrams Edition)
- يفتح بحجم الشاشة الكامل (Maximized) مع إمكانية التصغير والتكبير بحرية.
- يحتوي على مخططات توضيحية مدمجة (Built-in Interactive Vector Diagrams) لكل نظام من الأنظمة الخمسة،
  تُرسَم مباشرة داخل البرنامج وتعمل 100% حتى بعد التحويل إلى EXE بدون الحاجة لأي ملفات صور خارجية!
- يدعم أيضاً عرض أي صور خارجية (PNG/JPG) إذا وضعها المستخدم بجانب الملف.
"""

import os
import math
import tkinter as tk
from tkinter import ttk, messagebox

# ==============================================================================
# قاعدة البيانات الهندسية التفصيلية
# ==============================================================================
SYSTEMS_DATA = [
    {
        "id": "cctv",
        "name": "1. نظام كاميرات المراقبة (IP CCTV)",
        "short": "IP CCTV",
        "color": "#1d4ed8",
        "accent": "#dbeafe",
        "image_hint": "cctv_diagram.png",
        "overview": (
            "نظام مراقبة مرئية رقمي يعتمد على بروتوكول الإنترنت (IP) لنقل الفيديو عالي الدقة "
            "عبر كابلات الشبكة مع تغذية الكاميرات بالكهرباء عبر نفس الكابل (PoE/PoE+). "
            "يتكامل مع أنظمة التسجيل (NVR) أو منصات إدارة الفيديو (VMS مثل Milestone XProtect) "
            "وتُخزن التسجيلات على أقراص مخصصة للعمل المتواصل 24/7."
        ),
        "signal_flow": "Camera (IP/PoE+)  ──Cat6A (≤90m)──▶  Access PoE+ Switch  ──Fiber (1G/10G)──▶  Core Switch  ──▶  NVR / VMS Server (WD Purple)  ──▶  Control Room Workstation",
        "brands": "Hikvision • Bosch • Hanwha Vision • Milestone XProtect • Western Digital • Seagate SkyHawk AI",
        "standards": "ONVIF Profile S/G/T • H.265+/H.264 • IEEE 802.3af/at (PoE/PoE+) • IP67 / IK10",
        "components": [
            {
                "name": "كاميرا قبة داخلية (Indoor Dome IP Camera)",
                "role": "المراقبة الداخلية في المكاتب، الممرات، الردهات، والمناطق التي تتطلب مظهراً مدمجاً ومقاومة للتخريب.",
                "specs": "دقة 2MP / 4MP / 8MP، عدسة 2.8mm (زاوية واسعة ~100°)، WDR 120dB، حماية IK10/IP67، ميكروفون مدمج.",
                "connection": "كابل Cat6A واحد متصل بمنفذ PoE (802.3af) على السويتش، استهلاك عادة 6W–8W.",
                "boq_note": "حدد نوع السقف (جبس/خرسانة) لإضافة قواعد التثبيت (Pendant / Wall Mount Brackets) إن لزم.",
                "pitfall": "تركيب كاميرا بدون WDR حقيقي أمام أبواب زجاجية أو مداخل مشمسة يسبب ظلام وجوه الأشخاص."
            },
            {
                "name": "كاميرا خارجية (Outdoor Bullet IP Camera)",
                "role": "المراقبة الخارجية للأسوار، المداخل، الجراجات، والمناطق المكشوفة ذات الإضاءة الضعيفة أو المنعدمة.",
                "specs": "حماية IP67، إضاءة ليلية IR حتى 30–60م أو ColorVu/Hybrid Light، عدسة ثابتة أو Varifocal، WDR 120dB.",
                "connection": "كابل Cat6A خارجي (Outdoor PE) داخل مواسير أو Conduit، منفذ PoE/PoE+.",
                "boq_note": "أضف علب تجميع مقاومة للماء (Junction Boxes / Weatherproof) لحماية كونكتور الـ RJ45 من الرطوبة.",
                "pitfall": "استخدام كابل داخلي PVC في الشمس والمطر يؤدي لتشقق العزل وتلف الكاميرا والسويتش."
            },
            {
                "name": "عدسة متغيرة البعد البؤري (Motorized Varifocal)",
                "role": "تعديل زاوية الرؤية والـ Zoom والـ Focus عن بُعد من البرنامج (مثلاً 2.7–13.5mm) للتركيز على بوابات أو لوحات سيارات.",
                "specs": "ضبط كهربائي Auto-Focus، مثالية لمسافات متغيرة أو كاميرات المداخل الرئيسية.",
                "connection": "تستهلك طاقة أعلى قليلاً (حتى 12.5W)، يفضل تخصيص PoE+.",
                "boq_note": "فرق السعر كبير عن العدسة الثابتة؛ لا تستخدمها في كل الأماكن بل حيث تتطلب مسافة الرؤية ضبطاً دقيقاً.",
                "pitfall": "الاعتماد على الكاميرا الثابتة 2.8mm عند بوابة تبعد 15 متراً يفشل في تمييز الملامح أو اللوحات."
            },
            {
                "name": "سويتش الشبكة (PoE+ Access Switch)",
                "role": "تجميع كابلات الكاميرات ونقل بياناتها مع تغذيتها بالطاقة عبر نفس الكابل (Data + Power).",
                "specs": "8/16/24/48 منفذ Gigabit PoE+، قدرة PoE Budget كافية (مثلاً 240W–370W لـ 24 بورت)، منافذ SFP/SFP+ للربط بالفايبر.",
                "connection": "كل كاميرا على منفذ، والرابط الصاعد (Uplink) عبر فايبر إلى السويتش الرئيسي أو الـ NVR.",
                "boq_note": "لا تقسم المنافذ فقط؛ احسب إجمالي استهلاك الواط للكاميرات + 20% احتياطي للـ PoE Budget.",
                "pitfall": "امتلاء الـ PoE Budget قبل امتلاء المنافذ يسبب فصل الكاميرات عشوائياً ليلاً عند تشغيل الـ IR."
            },
            {
                "name": "جهاز التسجيل الشبكي (NVR) أو خادم VMS",
                "role": "استقبال البث، إدارة المستخدمين والصلاحيات، التحليل الذكي (AcuSense / AI)، وتخزين الفيديو على الهاردات.",
                "specs": "عدد القنوات (16/32/64/128 CH)، عرض نطاق الدخول (Incoming Bandwidth بالميجابت/ثانية)، عدد فتحات الهاردات (2/4/8/16 Bays)، دعم RAID 5/6 في المشاريع الكبيرة.",
                "connection": "منفذ شبكة 1G/10G بالسويتش الرئيسي، مخرج HDMI/DP للشاشة، وتوصيله حتماً بالـ UPS.",
                "boq_note": "في المشاريع الضخمة افصل تراخيص الكاميرات (VMS Camera Licenses) وتراخيص الدعم السنوي (Care Plus/SUP).",
                "pitfall": "شراء NVR يدعم 32 كاميرا لكن Incoming Bandwidth ضعيف فيحدث تقطيع عند رفع الدقة."
            },
            {
                "name": "هاردات المراقبة (Surveillance HDD)",
                "role": "تخزين التسجيلات على مدار الساعة (90% كتابة / 10% قراءة) بدون سقوط إطارات (Frame Drops).",
                "specs": "مخصصة 24/7 مثل WD Purple / SkyHawk، سرعة 7200RPM في السعات الكبيرة (8TB/10TB/12TB)، ذاكرة Cache كبيرة.",
                "connection": "تُركب داخلياً عبر SATA داخل الـ NVR أو السيرفر.",
                "boq_note": "قارن بين استخدام هارد 10TB واحد أو تقسيم السعة على هاردين 4TB/6TB حسب عدد الـ Bays المتاحة والتكلفة.",
                "pitfall": "استخدام هاردات كمبيوتر عادية (Desktop Blue/Green) يؤدي لتلف سريع وفقدان التسجيلات عند الحاجة."
            },
            {
                "name": "محطة المراقبة والشاشات (Workstation & Monitors)",
                "role": "عرض البث المباشر (Live View) والبحث في التسجيلات (Playback) بغرفة الأمن والتحكم.",
                "specs": "كمبيوتر ببطاقة شاشة تدعم فك تشفير H.265 لعدة شاشات، شاشات 24/7 Commercial Grade أو 4K.",
                "connection": "موصل بالشبكة المحلية (LAN) مع صلاحيات عرض فقط أو إدارة حسب الوظيفة.",
                "boq_note": "حدد ما إذا كانت الشاشات عادية للمكتب أم شاشات مخصصة للعمل المتواصل 24/7 (Video Wall / Commercial).",
                "pitfall": "نسيان حساب قوة كارت الشاشة لفك تشفير 16–32 كاميرا بدقة 4MP معاً يسبب بطء شديد."
            },
            {
                "name": "الكابلات والملحقات (Cat6A / RJ45 / Surge Protection)",
                "role": "نقل البيانات والطاقة بأقل فقد وحماية الأجهزة من التداخل الكهرومغناطيسي أو الصواعق في الكاميرات الخارجية.",
                "specs": "نحاس صافي (Pure Copper) 23AWG، فئة Cat6 أو Cat6A، موصلات معتمَدة، واقيات صواعق (Surge Arrestors) للأماكن المفتوحة.",
                "connection": "يمتد من الكاميرا للباتش بانل في الراك بحد أقصى 90 متر.",
                "boq_note": "أضف دائماً 10%–15% نسبة هالك (Waste/Slack) في حساب الكابلات.",
                "pitfall": "استخدام كابلات CCA (ألمنيوم مطلي نحاس) يسبب هبوط جهد وفقدان اتصال في الكاميرات."
            },
        ]
    },
    {
        "id": "networking",
        "name": "2. نظام الشبكات النشطة (Active Networking)",
        "short": "Networking",
        "color": "#0f766e",
        "accent": "#ccfbf1",
        "image_hint": "networking_diagram.png",
        "overview": (
            "العمود الفقري لنقل البيانات والإنترنت داخل المبنى بسرعة وأمان وموثوقية. "
            "يربط بين جميع الأنظمة (أجهزة الكمبيوتر، هواتف IP، نقاط الواي فاي، الكاميرات، السيرفرات) "
            "عبر هيكل هرمي من جدار الحماية (Firewall) ثم السويتش الرئيسي (Core) ثم سويتشات الوصول (Access)."
        ),
        "signal_flow": "ISP Fiber  ──▶  Firewall / Security Gateway  ──10G Fiber──▶  Core Switch  ──SFP+ Fiber──▶  Access PoE+ Switches  ──Cat6A──▶  PCs / IP Phones / Access Points",
        "brands": "Cisco • Huawei eKitEngine / CloudEngine • Juniper • Aruba (HPE) • Fortinet",
        "standards": "IEEE 802.3at/bt • IEEE 802.11ax (Wi-Fi 6/6E) • 802.1Q VLAN • L2/L3 Routing",
        "components": [
            {
                "name": "جدار الحماية (Firewall / NGFW)",
                "role": "خط الدفاع الأول للشبكة؛ يحمي من الاختراقات، ينظم الصلاحيات، يفصل الشبكات (VLANs)، ويدير خطوط الإنترنت والـ VPN.",
                "specs": "معدل التمرير (Firewall & Threat Protection Throughput)، عدد المنافذ 1G/10G، تراخيص الحماية السنوية (UTM/ATP).",
                "connection": "يربط بين مودم/راوتر مزود الخدمة (WAN) والسويتش الرئيسي (LAN).",
                "boq_note": "حدد مدة الترخيص (1 سنة أو 3 سنوات أو 5 سنوات) ووضّح هل المطلوب جهاز واحد أم High Availability (HA Pair).",
                "pitfall": "شراء Firewall بدون تفعيل أو تسعير رخصة الحماية يجعله مجرد راوتر عادي."
            },
            {
                "name": "السويتش الرئيسي (Core / Aggregation Switch)",
                "role": "قلب الشبكة الذي يجمع جميع سويتشات الأدوار (Access Switches) ويوجه البيانات بين الـ VLANs المختلفة (Layer 3).",
                "specs": "منافذ فايبر SFP+/SFP28 عالية السرعة (10G/25G)، سعة تحويل عالية (Switching Capacity)، مزودا طاقة احتياطيان (Redundant PSU).",
                "connection": "يربط بالـ Firewall وبالسيرفرات وبكل سويتش فرعي في الأدوار عبر الفايبر.",
                "boq_note": "تأكد من وجود Dual Power Supply في السويتش الرئيسي لضمان عدم توقف المبنى بالكامل عند عطل باور واحد.",
                "pitfall": "عدم تطابق سرعة منافذ الـ Uplink مع وحدات الـ SFP المطلوبة."
            },
            {
                "name": "سويتشات الوصول (Access PoE+ Switches)",
                "role": "توزيع الشبكة والطاقة على نقاط المستخدمين النهائيين (أجهزة كمبيوتر، هواتف IP، نقاط واي فاي، كاميرات).",
                "specs": "24 أو 48 منفذ 1G/2.5G، PoE+ (802.3at) أو PoE++ (802.3bt)، 4 منافذ SFP/SFP+ للـ Uplink.",
                "connection": "يربط بالباتش بانل النحاسي في نفس الراك عبر Patch Cords، وبالـ Core عبر الفايبر.",
                "boq_note": "أضف دائماً 15%–20% منافذ احتياطية (Spare Ports) للتوسعات المستقبلية.",
                "pitfall": "دمج كاميرات المراقبة مع أجهزة الموظفين في نفس الـ VLAN بدون عزل أمني."
            },
            {
                "name": "وحدات الفايبر (SFP / SFP+ Transceivers)",
                "role": "تحويل الإشارة الكهربائية داخل السويتش إلى إشارة ضوئية للربط عبر كابلات الفايبر بين الراكات والمباني.",
                "specs": "السرعة (1G SFP أو 10G SFP+)، نوع الفايبر (SMF لمسافات طويلة 10km أو MMF لمسافات قصيرة 300m–550m).",
                "connection": "تُركّب في منافذ الـ SFP بالسويتش وتوصل بكابل Patch Cord Fiber.",
                "boq_note": "تُحسب بالأزواج: كل رابط فايبر يحتاج وحدتين (واحدة في الـ Core وواحدة في الـ Access).",
                "pitfall": "طلب وحدة SFP Single-Mode بينما كابل الفايبر الممدود Multi-Mode يؤدي لعدم عمل الرابط."
            },
            {
                "name": "نقاط الوصول اللاسلكية (Wireless Access Points - APs)",
                "role": "تغطية المبنى بشبكة Wi-Fi سريعة ومستقرة مع دعم التجوال السلس (Roaming) وكثافة المستخدمين العالية.",
                "specs": "Wi-Fi 6 / Wi-Fi 6E / Wi-Fi 7، هوائيات داخلية أو خارجية، تغذية PoE+/PoE++، إدارة مركزية.",
                "connection": "كابل Cat6A مباشر من سويتش PoE+ (للسرعات العالية يفضل Cat6A ومنفذ Multi-Gig).",
                "boq_note": "في المباني الكبيرة أو ذات الحوائط الخرسانية، لا تخمّن العدد — اعتمد على دراسة التغطية (Wi-Fi Heatmap).",
                "pitfall": "تركيب AP داخل سقف معدني مغلق أو خلف كمرات خرسانية يقتل الإشارة."
            },
            {
                "name": "وحدة التحكم بالواي فاي (WLC / Cloud Management)",
                "role": "إدارة جميع نقاط الواي فاي وتوحيد الإعدادات والأمان والتحديثات ومراقبة الأداء من لوحة تحكم واحدة.",
                "specs": "قد تكون جهازاً مستقلاً (Appliance)، أو مدمجة (Embedded) داخل السويتش/الـ AP، أو سحابية (Cloud Controller).",
                "connection": "تتصل بالشبكة المحلية (LAN) لإدارة جميع الـ APs في مختلف الأدوار.",
                "boq_note": "تحقق مما إذا كانت الماركة تتطلب ترخيص إدارة لكل AP (مثلاً Per-AP License) وتكلفة التجديد.",
                "pitfall": "نسيان تسعير تراخيص الـ Cloud Management في الـ BOQ يسبب خسارة عند التوريد."
            },
        ]
    },
    {
        "id": "passive",
        "name": "3. البنية التحتية والكابلات (Passive Cabling)",
        "short": "Passive",
        "color": "#047857",
        "accent": "#d1fae5",
        "image_hint": "passive_diagram.png",
        "overview": (
            "الأساس الفيزيائي الذي يضمن عمر الشبكة وكفاءتها لـ 15–25 سنة قادمة. "
            "يشمل الراكات، مسارات الكابلات، الكابلات النحاسية والفايبر، الباتش بانل، المخارج الجدارية، "
            "والاختبارات القياسية (Fluke / OTDR) لاعتماد النظام بضمان المصنع."
        ),
        "signal_flow": "Data Outlet (Faceplate/Keystone)  ──Cat6A Solid──▶  Patch Panel (in Rack)  ──Patch Cord──▶  Switch  ──Fiber Patch──▶  ODF (Fiber Tray)  ──Backbone Fiber──▶  Main Rack (MDF)",
        "brands": "R&M • Nexans • Panduit • CommScope • Schneider • Toten (Racks)",
        "standards": "ANSI/TIA-568 • ISO/IEC 11801 • Fluke Channel/Permanent Link • OTDR / Power Meter",
        "components": [
            {
                "name": "خزانة السيرفرات والشبكة (42U / 24U / 12U Rack)",
                "role": "تجميع وتأمين وتبريد السويتشات، الباتش بانل، أجهزة التسجيل، السيرفرات، والـ UPS في بيئة منظمة.",
                "specs": "عرض 600mm أو 800mm (الـ 800mm أفضل لتمرير الكابلات)، عمق 600/800/1000mm، مراوح تبريد، أبواب مثقبة للتهوية.",
                "connection": "تُثبت بالأرض أو الحائط وتُؤرّض (Grounding/Earthing) لحماية الأجهزة.",
                "boq_note": "احسب ارتفاع كل جهاز بالـ U + اترك 25%–30% فراغاً داخل الراك للتهوية والتوسعات.",
                "pitfall": "شراء راك عمق 600mm لسيرفر أو UPS عمقه 800mm يمنع إغلاق الباب."
            },
            {
                "name": "وحدة توزيع الطاقة (PDU)",
                "role": "توزيع الكهرباء داخل الراك بأمان على جميع الأجهزة مع إمكانية وجود قاطع حماية أو قياس للأحمال.",
                "specs": "أفقية (1U) أو رأسية (0U)، مخارج C13/C19 أو Schuko، قدرة 16A أو 32A، Basic أو Metered/Smart.",
                "connection": "توصل بمخرج الـ UPS داخل الراك.",
                "boq_note": "تأكد من نوع الفيش (Plug Type) للأجهزة التي ستدخل الراك قبل اختيار مخارج الـ PDU.",
                "pitfall": "الاعتماد على مشتركات كهرباء عادية منزلية داخل راك سيرفرات خطر حريق."
            },
            {
                "name": "باتش بانل الفايبر (ODF / Fiber Patch Panel)",
                "role": "تجميع، حماية، ولحام (Fusion Splicing) شعيرات كابل الفايبر القادم بين الأدوار أو المباني.",
                "specs": "1U أو 2U، سعة 12/24/48 منفذ، منافذ LC Duplex أو SC، يشمل Pigtails وAdapters وSplice Trays.",
                "connection": "يستقبل كابل الفايبر الرئيسي (Backbone) ويُربط بالسويتش عبر Fiber Patch Cords.",
                "boq_note": "لا تنسَ احتساب تكلفة لحام الفايبر (Splicing) لكل شعيرة (Core) في بند التنفيذ والاختبار.",
                "pitfall": "ثني كابل الفايبر بزاوية حادة داخل الـ ODF يسبب كسر الشعيرة أو ارتفاع الفقد (Attenuation)."
            },
            {
                "name": "الباتش بانل النحاسي (Cat6 / Cat6A Patch Panel)",
                "role": "نقطة النهاية المنظمة لجميع الكابلات النحاسية القادمة من المخارج الجدارية، بدلاً من تركيب RJ45 مباشرة بالسويتش.",
                "specs": "24 أو 48 منفذ، Unloaded أو Loaded، Shielded (STP) لـ Cat6A أو Unshielded (UTP).",
                "connection": "الجانب الخلفي يُثبت فيه كابل الحائط، والأمامي يُربط بالسويتش عبر Patch Cord.",
                "boq_note": "احسب عدد الباتش بانل: إجمالي نقاط الشبكة ÷ 24 (مع زيادة لتنظيم الترقيم والفصل).",
                "pitfall": "توصيل كابل الحائط الصلب مباشرة في السويتش يسبب إجهاداً وتلفاً لمنافذ السويتش مع الزمن."
            },
            {
                "name": "منظم الكابلات (Cable Manager)",
                "role": "تنظيم كابلات الباتش بين الباتش بانل والسويتش لمنع الفوضى وتسهيل الصيانة وتحسين التهوية.",
                "specs": "أفقي (1U أو 2U بغطاء) أو رأسي بجانب الراك.",
                "connection": "يركب بين كل باتش بانل وسويتش داخل الراك.",
                "boq_note": "القاعدة العملية: 1 منظم كابلات لكل 1 باتش بانل تقريباً.",
                "pitfall": "تجاهل منظمات الكابلات يجعل الراك كتلة متشابكة يصعب تتبع أي عطل فيها."
            },
            {
                "name": "كابلات الباتش (Copper & Fiber Patch Cords)",
                "role": "وصلات قصيرة مرنة جاهزة ومختبرة من المصنع للربط بين الباتش بانل والسويتش أو بين الحائط والجهاز.",
                "specs": "أطوال 0.5م / 1م داخل الراك، و2م / 3م عند المستخدم، بنفس فئة الكابل الرئيسي (Cat6A مع Cat6A).",
                "connection": "موصلات جاهزة لا تُكبس يدوياً.",
                "boq_note": "لكل نقطة بيانات (Outlet) احسب: 1 باتش كورد داخل الراك + 1 باتش كورد عند المستخدم.",
                "pitfall": "كبس كابلات الباتش يدوياً في الموقع يفقد النظام شهادة الضمان (System Warranty)."
            },
            {
                "name": "المخارج الجدارية (Faceplate, Back Box, Keystone Jack)",
                "role": "نقطة التوصيل النهائية التي يستخدمها الموظف أو الجهاز لتوصيل الكابل بالشبكة.",
                "specs": "مخرج مفرد أو مزدوج (Single/Dual Port)، غطاء حائط (Faceplate)، ولقمة نحاسية (Keystone Jack).",
                "connection": "تُثبت على الحائط أو علبة الأرضية (Floor Box).",
                "boq_note": "أضف الترقيم القياسي (Labeling) لكل مخرج جداري ومقابله على الباتش بانل.",
                "pitfall": "استخدام علب أرضية أو حائط بدون عمق كافٍ يؤدي لثني الكابل خلف الـ Keystone وفشل اختبار Fluke."
            },
            {
                "name": "اختبارات الاعتماد (Fluke & OTDR Testing)",
                "role": "قياس جودة كل رابط نحاسي أو فايبر للتأكد من مطابقته للمعايير العالمية وعدم وجود تداخل أو فقد إشارة.",
                "specs": "تقارير Fluke Permanent Link للنحاس، وتقارير OTDR + Power Meter للفايبر.",
                "connection": "يُنفذ بعد الانتهاء من التمديد والتركيب قبل التسليم النهائي.",
                "boq_note": "افصله كبند واضح في العرض الفني والمالي لأنه شرط استلام الاستشاري والضمان.",
                "pitfall": "استلام المشروع بدون تقارير Fluke يعرض الشبكة لأعطال بطء متقطعة يصعب اكتشافها."
            },
        ]
    },
    {
        "id": "pa",
        "name": "4. نظام النداء العام والصوتيات (Public Address - PA)",
        "short": "Public Address",
        "color": "#b45309",
        "accent": "#fef3c7",
        "image_hint": "pa_diagram.png",
        "overview": (
            "نظام لبث الإعلانات الصوتية، النداءات الداخلية، والموسيقى الخلفية في المباني، "
            "مع إمكانية ربطه بنظام إنذار الحريق (Fire Alarm Interface) لإذاعة رسائل الإخلاء الصوتي (EVAC) في الطوارئ."
        ),
        "signal_flow": "Paging Mic / BGM / Fire Alarm  ──▶  Audio Matrix Mixer  ──▶  Power Amplifier (100V Line)  ──Speaker Cable──▶  Zone Speakers (Ceiling / Wall / Horn)",
        "brands": "FBT • PASO • Bosch (Plena/Praesensa) • TOA • Honeywell",
        "standards": "100V Line System • EN 54-16 / EN 54-24 (للإخلاء الصوتي)",
        "components": [
            {
                "name": "ميكروفون النداء (Paging Microphone)",
                "role": "يوضع في مكتب الاستقبال أو غرفة الأمن لإرسال نداءات صوتية محددة لمنطقة واحدة (Zone) أو لكل المبنى (All Call).",
                "specs": "أزرار اختيار المناطق، جرس تنبيه قبل الحديث (Chime)، زر Push-to-Talk.",
                "connection": "يتصل بوحدة التحكم عبر كابل شبكة/إشارة محمي (Shielded).",
                "boq_note": "حدد عدد ميكروفونات النداء وأولوية كل واحد (مثلاً: ميكروفون الأمن أولويته أعلى من الاستقبال).",
                "pitfall": "عدم تحديد الأولويات (Priorities) يؤدي لتداخل صوت الموسيقى مع نداء الطوارئ."
            },
            {
                "name": "وحدة التحكم والمكسر (Audio Matrix / Controller)",
                "role": "مركز معالجة الصوت؛ يجمع مصادر الصوت (ميكروفون، موسيقى خلفية، رسائل مسجلة) ويوزعها على المناطق.",
                "specs": "عدد المدخلات والمخرجات (Zones)، إمكانية الربط مع نظام إنذار الحريق (Dry Contact / Integration).",
                "connection": "تُركّب داخل راك الصوتيات وتغذي مضخمات الصوت.",
                "boq_note": "تحقق من عدد المناطق المطلوبة (Zones) مع ترك منطقة أو اثنتين احتياطياً للتوسع.",
                "pitfall": "توصيل كل سماعات المبنى في منطقة واحدة يمنع توجيه النداء لقسم محدد."
            },
            {
                "name": "مضخم الصوت (Power Amplifier)",
                "role": "رفع قدرة الإشارة الصوتية لتشغيل عدد كبير من السماعات عبر خط 100 فولت لمسافات طويلة دون فقدان الجودة.",
                "specs": "القدرة بالواط (120W / 240W / 480W / 500W)، خرج 100V، حماية من القصر والحرارة.",
                "connection": "يأخذ إشارة من المكسر ويغذي كابل خط السماعات لكل منطقة.",
                "boq_note": "القاعدة الذهبية: إجمالي واط السماعات في المنطقة × 1.25 (هامش أمان 25%).",
                "pitfall": "تحميل المضخم بنسبة 100% أو أكثر يسبب سخونته وتشوه الصوت وتلفه."
            },
            {
                "name": "سماعات السقف (Ceiling Speakers)",
                "role": "توزيع صوت متجانس ومريح في المكاتب والممرات ذات الأسقف المستعارة.",
                "specs": "قدرة 3W / 6W / 10W (Tapping)، مقاس 5\" أو 6\"، معدن/بلاستيك (ومقاومة للحريق EN 54 في أنظمة الإخلاء).",
                "connection": "توصل على التوازي (Parallel) في خط 100V.",
                "boq_note": "الضبط الافتراضي (Tap) يؤثر مباشرة على حجم المضخم المطلوب.",
                "pitfall": "توزيع السماعات بمسافات واسعة جداً يخلق مناطق صمت وأخرى صوتها مزعج."
            },
            {
                "name": "السماعات الجدارية (Wall-Mount Speakers)",
                "role": "تُركّب على الجدران أو الأعمدة في الأماكن بدون سقف مستعار (قاعات، سلالم، مكاتب عالية).",
                "specs": "قدرة 10W–30W، زاوية توجيه قابلة للضبط (Bracket).",
                "connection": "خط 100V على التوازي.",
                "boq_note": "تُحسب كميتها حسب ارتفاع الجدار ومستوى الضوضاء المحيط.",
                "pitfall": "استخدام سماعة داخلية في سلم أو جراج مكشوف يقلل عمرها الافتراضي."
            },
            {
                "name": "سماعات الهورن (Horn Speakers)",
                "role": "بث نداءات صوتية عالية الوضوح والمدى في المناطق الصاخبة أو المفتوحة (جراجات، مخازن، ساحات خارجية).",
                "specs": "مقاومة للعوامل الجوية IP65/IP66، قدرة 15W / 30W / 40W.",
                "connection": "خط 100V بكابل خارجي محمي.",
                "boq_note": "ممتازة للنداء والإخلاء، لكنها غير مناسبة للموسيقى الخلفية.",
                "pitfall": "استخدام الهورن في مكاتب هادئة يسبب صوتاً حاداً ومزعجاً."
            },
        ]
    },
    {
        "id": "ups",
        "name": "5. نظام الطاقة الاحتياطية (On-Line UPS)",
        "short": "On-Line UPS",
        "color": "#4338ca",
        "accent": "#e0e7ff",
        "image_hint": "ups_diagram.png",
        "overview": (
            "نظام حماية وتغذية كهربائية مستمرة يوفر موجة جيبية نقية (Pure Sine Wave) "
            "للأجهزة الحساسة (الراكات، السويتشات، NVR، السيرفرات) بدون أي لحظة انقطاع (0ms Transfer Time) "
            "عند سقوط الكهرباء العمومية أو تذبذب الجهد."
        ),
        "signal_flow": "Utility AC Input  ──▶  Rectifier (AC→DC)  ──▶  Battery Bank (DC)  ──▶  Inverter (DC→AC Pure)  ──▶  PDU / Critical Rack Loads  [+ SNMP Card ──LAN──▶ Alerts]",
        "brands": "APC (Schneider Electric) • Eaton • Vertiv (Liebert) • Riello",
        "standards": "Double-Conversion On-Line (VFI-SS-111) • IEC 62040 • SNMP v3",
        "components": [
            {
                "name": "وحدة الـ UPS (Double-Conversion On-Line)",
                "role": "عزل الأجهزة تماماً عن مشاكل الكهرباء العمومية (الانقطاع، الهبوط، الارتفاع المفاجئ، والضوضاء) بوقت تحويل صفر (0ms).",
                "specs": "القدرة بالـ kVA / kW (مثلاً 3kVA / 2.4kW مثل APC SRV3KIL)، معامل القدرة (0.8 إلى 1.0)، شكل Rack-Mount أو Tower.",
                "connection": "يدخل لها مصدر الكهرباء العمومية (بقاطع مناسب)، ويخرج منها للـ PDU والأجهزة.",
                "boq_note": "حدد بوضوح هل المطلوب Rack-Mount (مع Rail Kit) أم Tower، وكم دقيقة تشغيل مطلوبة (Runtime).",
                "pitfall": "اختيار Line-Interactive UPS بدلاً من On-Line لحماية سيرفرات أو كاميرات حرجة."
            },
            {
                "name": "بنك البطاريات (Battery Bank / EBM)",
                "role": "تخزين الطاقة الكهربائية DC لتغذية العاكس وتشغيل الأحمال طوال فترة انقطاع الكهرباء العمومية.",
                "specs": "جهد الـ DC Bus (مثلاً 72V أو 96V)، سعة البطارية (Ah)، بطاريات VRLA AGM أو Lithium-Ion.",
                "connection": "تُربط على التوالي/التوازي بوحدة الـ UPS عبر كابل بطاريات محمي.",
                "boq_note": "البطاريات هي أكبر عامل يتحكم في السعر والمساحة؛ اطلب دائماً منحنى زمن التشغيل (Runtime Table).",
                "pitfall": "تركيب البطاريات في غرفة حارة (>30°C) يختصر عمرها الافتراضي إلى النصف."
            },
            {
                "name": "كارت الشبكة (SNMP Network Management Card)",
                "role": "مراقبة حالة الـ UPS، نسبة الحمل، حرارة البطارية، والجهد عن بُعد عبر الشبكة مع إرسال تنبيهات (Email/SNMP) قبل نفاد البطاريات.",
                "specs": "مثال: APC APVS9601، يدعم واجهة ويب وبروتوكولات SNMP، وبعضها يدعم حساس حرارة/رطوبة.",
                "connection": "يركب في فتحة الـ SmartSlot الخلفية بالـ UPS ويوصل بكابل شبكة إلى السويتش.",
                "boq_note": "تحقق من التوافق التام بين موديل كارت الـ SNMP وموديل الـ UPS (مثلاً عائلة Easy UPS SRV).",
                "pitfall": "ترك الـ UPS بدون SNMP Card يعني أن مسؤول الـ IT لن يعلم بانقطاع الكهرباء إلا بعد توقف السيرفرات."
            },
            {
                "name": "مفتاح الباي باس (Maintenance Bypass Switch)",
                "role": "تمرير الكهرباء العمومية مباشرة للأحمال أثناء صيانة أو استبدال وحدة الـ UPS دون فصل الأجهزة أو توقف العمل.",
                "specs": "يدوي (External Make-Before-Break) أو مدمج (Internal Bypass).",
                "connection": "يركب بالتوازي مع خط دخول وخروج الـ UPS.",
                "boq_note": "مهم جداً في غرف السيرفرات والمشاريع الحرجة (موصى به للقدرات 3kVA فأكثر).",
                "pitfall": "عدم وجود Bypass يضطرك لإطفاء كل السيرفرات والشبكة لأي صيانة بسيطة للـ UPS."
            },
        ]
    }
]


# ==============================================================================
# رسام المخططات المدمجة (Built-in Vector Diagrams - لا يعتمد على أي ملف خارجي!)
# ==============================================================================
def draw_node(canvas, x, y, w, h, title, subtitle, fill, outline, text_color="white"):
    r = 10
    pts = [
        x + r, y, x + w - r, y, x + w, y, x + w, y + r,
        x + w, y + h - r, x + w, y + h, x + w - r, y + h,
        x + r, y + h, x, y + h, x, y + h - r, x, y + r, x, y
    ]
    canvas.create_polygon(pts, smooth=True, fill=fill, outline=outline, width=2)
    canvas.create_text(x + w / 2, y + h * 0.36, text=title, fill=text_color,
                       font=("Segoe UI", 9, "bold"), justify="center")
    if subtitle:
        canvas.create_text(x + w / 2, y + h * 0.69, text=subtitle, fill="#e2e8f0" if text_color == "white" else "#475569",
                           font=("Segoe UI", 8), justify="center")


def draw_arrow(canvas, x1, y1, x2, y2, label="", color="#334155"):
    canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, width=2.2, fill=color)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 11
        canvas.create_rectangle(mx - 38, my - 8, mx + 38, my + 8, fill="#f8fafc", outline="")
        canvas.create_text(mx, my, text=label, fill=color, font=("Segoe UI", 8, "bold"))


def draw_system_diagram(canvas, sys_id, w, h):
    canvas.delete("all")
    if w < 200 or h < 120:
        return
    # Soft grid background
    for gx in range(0, w, 36):
        canvas.create_line(gx, 0, gx, h, fill="#e2e8f0")
    for gy in range(0, h, 36):
        canvas.create_line(0, gy, w, gy, fill="#e2e8f0")

    cy = h / 2
    # Header tag
    canvas.create_rectangle(14, 10, 290, 34, fill="#0f172a", outline="")
    canvas.create_text(152, 22, text=f"مخطط توضيحي مدمج: {sys_id.upper()}", fill="white", font=("Segoe UI", 9, "bold"))

    # Compute responsive node positions
    nw, nh = min(155, max(110, int(w * 0.165))), min(76, max(58, int(h * 0.28)))
    pad = 26

    if sys_id == "cctv":
        x1 = pad
        x2 = int(w * 0.28)
        x3 = int(w * 0.53)
        x4 = int(w * 0.78)
        draw_node(canvas, x1, cy - nh - 14, nw, nh, "Dome IP Camera", "داخلية (IK10 / PoE)", "#1d4ed8", "#1e3a8a")
        draw_node(canvas, x1, cy + 14, nw, nh, "Bullet IP Camera", "خارجية (IP67 / IR)", "#2563eb", "#1e40af")
        draw_node(canvas, x2, cy - nh / 2, nw, nh, "PoE+ Switch", "Data + Power (802.3at)", "#0f766e", "#115e59")
        draw_node(canvas, x3, cy - nh / 2, nw, nh, "NVR / VMS Server", "WD Purple 24/7 HDD", "#334155", "#0f172a")
        draw_node(canvas, x4, cy - nh / 2, nw, nh, "Workstation", "Live View & Playback", "#4338ca", "#312e81")
        draw_arrow(canvas, x1 + nw, cy - nh / 2 - 14, x2, cy - 8, "Cat6A", "#1d4ed8")
        draw_arrow(canvas, x1 + nw, cy + nh / 2 + 14, x2, cy + 8, "Cat6A", "#1d4ed8")
        draw_arrow(canvas, x2 + nw, cy, x3, cy, "Fiber / 1G", "#0f766e")
        draw_arrow(canvas, x3 + nw, cy, x4, cy, "LAN / HDMI", "#334155")

    elif sys_id == "networking":
        x1 = pad
        x2 = int(w * 0.22)
        x3 = int(w * 0.43)
        x4 = int(w * 0.64)
        x5 = int(w * 0.82)
        nw2 = min(135, max(98, int(w * 0.145)))
        draw_node(canvas, x1, cy - nh / 2, nw2, nh, "ISP Fiber", "خط الإنترنت", "#334155", "#0f172a")
        draw_node(canvas, x2, cy - nh / 2, nw2, nh, "Firewall (NGFW)", "حماية و VLANs", "#dc2626", "#991b1b")
        draw_node(canvas, x3, cy - nh / 2, nw2, nh, "Core Switch", "Layer 3 • 10G SFP+", "#0f766e", "#115e59")
        draw_node(canvas, x4, cy - nh / 2, nw2, nh, "Access PoE+", "توزيع الأدوار", "#0d9488", "#0f766e")
        draw_node(canvas, x5, cy - nh - 14, nw2, nh, "Wi-Fi 6 AP", "تغطية لاسلكية", "#0284c7", "#0369a1")
        draw_node(canvas, x5, cy + 14, nw2, nh, "PCs / IP Phones", "نقاط المستخدمين", "#475569", "#334155")
        draw_arrow(canvas, x1 + nw2, cy, x2, cy, "WAN", "#334155")
        draw_arrow(canvas, x2 + nw2, cy, x3, cy, "10G", "#dc2626")
        draw_arrow(canvas, x3 + nw2, cy, x4, cy, "Fiber", "#0f766e")
        draw_arrow(canvas, x4 + nw2, cy - 8, x5, cy - nh / 2 - 14, "PoE+", "#0284c7")
        draw_arrow(canvas, x4 + nw2, cy + 8, x5, cy + nh / 2 + 14, "Cat6A", "#475569")

    elif sys_id == "passive":
        x1 = pad
        x2 = int(w * 0.28)
        x3 = int(w * 0.53)
        x4 = int(w * 0.78)
        draw_node(canvas, x1, cy - nh / 2, nw, nh, "Data Outlet", "Faceplate + Keystone", "#047857", "#065f46")
        draw_node(canvas, x2, cy - nh - 14, nw, nh, "Patch Panel", "Cat6A 24/48 Port", "#059669", "#047857")
        draw_node(canvas, x2, cy + 14, nw, nh, "Cable Manager", "تنظيم داخل الراك", "#334155", "#0f172a")
        draw_node(canvas, x3, cy - nh / 2, nw, nh, "ODF (Fiber)", "لحام وتجميع فايبر", "#0f766e", "#115e59")
        draw_node(canvas, x4, cy - nh / 2, nw, nh, "42U Server Rack", "PDU + Grounding", "#1e293b", "#0f172a")
        draw_arrow(canvas, x1 + nw, cy, x2, cy - nh / 2 - 14, "≤90m", "#047857")
        draw_arrow(canvas, x2 + nw, cy - nh / 2 - 14, x3, cy - 8, "Patch", "#059669")
        draw_arrow(canvas, x2 + nw, cy + nh / 2 + 14, x3, cy + 8, "PDU", "#334155")
        draw_arrow(canvas, x3 + nw, cy, x4, cy, "Backbone", "#0f766e")

    elif sys_id == "pa":
        x1 = pad
        x2 = int(w * 0.28)
        x3 = int(w * 0.53)
        x4 = int(w * 0.78)
        draw_node(canvas, x1, cy - nh - 14, nw, nh, "Paging Mic", "استقبال / أمن", "#b45309", "#92400e")
        draw_node(canvas, x1, cy + 14, nw, nh, "Fire Alarm / BGM", "إخلاء / موسيقى", "#dc2626", "#991b1b")
        draw_node(canvas, x2, cy - nh / 2, nw, nh, "Audio Matrix", "معالجة وتوزيع Zones", "#d97706", "#b45309")
        draw_node(canvas, x3, cy - nh / 2, nw, nh, "Power Amplifier", "خط 100V (+25% هامش)", "#334155", "#0f172a")
        draw_node(canvas, x4, cy - nh - 14, nw, nh, "Ceiling / Wall", "سماعات داخلية", "#0f766e", "#115e59")
        draw_node(canvas, x4, cy + 14, nw, nh, "Horn Speakers", "جراجات وخارجي", "#0284c7", "#0369a1")
        draw_arrow(canvas, x1 + nw, cy - nh / 2 - 14, x2, cy - 8, "Mic", "#b45309")
        draw_arrow(canvas, x1 + nw, cy + nh / 2 + 14, x2, cy + 8, "Trigger", "#dc2626")
        draw_arrow(canvas, x2 + nw, cy, x3, cy, "Audio", "#d97706")
        draw_arrow(canvas, x3 + nw, cy - 8, x4, cy - nh / 2 - 14, "100V", "#0f766e")
        draw_arrow(canvas, x3 + nw, cy + 8, x4, cy + nh / 2 + 14, "100V", "#0284c7")

    elif sys_id == "ups":
        x1 = pad
        x2 = int(w * 0.28)
        x3 = int(w * 0.53)
        x4 = int(w * 0.78)
        draw_node(canvas, x1, cy - nh / 2, nw, nh, "Utility AC Input", "الكهرباء العمومية", "#475569", "#334155")
        draw_node(canvas, x2, cy - nh / 2, nw, nh, "Rectifier", "AC → DC", "#4338ca", "#312e81")
        draw_node(canvas, x2, cy + nh / 2 + 18, nw, 54, "Battery Bank", "تخزين DC (Runtime)", "#d97706", "#b45309")
        draw_node(canvas, x3, cy - nh / 2, nw, nh, "Inverter", "DC → AC Pure (0ms)", "#4f46e5", "#3730a3")
        draw_node(canvas, x4, cy - nh / 2, nw, nh, "PDU / Rack Loads", "سويتشات / NVR / سيرفر", "#0f766e", "#115e59")
        draw_node(canvas, x3, cy - nh - 46, nw, 46, "SNMP Card", "مراقبة وتنبيهات LAN", "#0284c7", "#0369a1")
        draw_arrow(canvas, x1 + nw, cy, x2, cy, "AC", "#475569")
        draw_arrow(canvas, x2 + nw / 2, cy + nh / 2, x2 + nw / 2, cy + nh / 2 + 18, "", "#d97706")
        draw_arrow(canvas, x2 + nw, cy, x3, cy, "DC Bus", "#4338ca")
        draw_arrow(canvas, x3 + nw, cy, x4, cy, "Pure AC", "#0f766e")
        draw_arrow(canvas, x3 + nw / 2, cy - nh / 2, x3 + nw / 2, cy - nh, "", "#0284c7")


# ==============================================================================
# التطبيق الرئيسي
# ==============================================================================
class ELVProApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ELV & Networking Engineering Reference Pro")
        self.geometry("1280x820")
        self.minsize(920, 580)
        self.configure(bg="#0f172a")

        # فتح البرنامج بحجم الشاشة الكامل مع إمكانية التصغير والتكبير بحرية
        try:
            self.state("zoomed")  # Windows
        except Exception:
            try:
                self.attributes("-zoomed", True)  # Linux
            except Exception:
                pass

        self.current_idx = 0
        self.photo_refs = {}

        self._setup_styles()
        self._build_topbar()
        self._build_main_layout()
        self.select_system(0)

    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background="#f1f5f9", borderwidth=0)
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=(14, 7),
                        background="#e2e8f0", foreground="#1e293b")
        style.map("TNotebook.Tab",
                  background=[("selected", "#ffffff")],
                  foreground=[("selected", "#0f172a")])
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=28,
                        background="#ffffff", fieldbackground="#ffffff", foreground="#0f172a")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"),
                        background="#e2e8f0", foreground="#0f172a", padding=6)
        style.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", "#0f172a")])

    def _build_topbar(self):
        bar = tk.Frame(self, bg="#0f172a", padx=20, pady=12)
        bar.pack(fill="x")
        left = tk.Frame(bar, bg="#0f172a")
        left.pack(side="left")
        tk.Label(left, text="ELV & Networking Engineering Reference Pro",
                 fg="#f8fafc", bg="#0f172a", font=("Segoe UI", 15, "bold")).pack(anchor="w")
        tk.Label(left, text="المرجع الهندسي الشامل  •  مخططات توضيحية مدمجة • مكونات ومواصفات • تسعير BOQ • حاسبات",
                 fg="#94a3b8", bg="#0f172a", font=("Segoe UI", 9)).pack(anchor="w")

        right = tk.Frame(bar, bg="#0f172a")
        right.pack(side="right")
        tk.Label(right, text="بحث في المكونات:", fg="#cbd5e1", bg="#0f172a", font=("Segoe UI", 9)).pack(side="left", padx=(0, 6))
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._refresh_components_table())
        ent = tk.Entry(right, textvariable=self.search_var, width=26, font=("Segoe UI", 9),
                       bg="#1e293b", fg="#f8fafc", insertbackground="#f8fafc", relief="flat", bd=5)
        ent.pack(side="left")

    def _build_main_layout(self):
        container = tk.Frame(self, bg="#f1f5f9")
        container.pack(fill="both", expand=True)

        sidebar = tk.Frame(container, bg="#1e293b", width=260)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="الأنظمة الهندسية", bg="#0f172a", fg="#e2e8f0",
                 font=("Segoe UI", 10, "bold"), pady=12).pack(fill="x")

        self.nav_buttons = []
        for idx, sys_data in enumerate(SYSTEMS_DATA):
            btn = tk.Button(
                sidebar, text=sys_data["name"], anchor="w", justify="left", wraplength=230,
                bg="#1e293b", fg="#e2e8f0", activebackground="#334155", activeforeground="white",
                relief="flat", padx=14, pady=12, font=("Segoe UI", 9, "bold"), cursor="hand2",
                command=lambda i=idx: self.select_system(i)
            )
            btn.pack(fill="x", pady=1)
            self.nav_buttons.append(btn)

        tk.Frame(sidebar, bg="#334155", height=1).pack(fill="x", pady=16)
        tk.Label(sidebar, text="المخططات مدمجة داخل البرنامج\nتعمل 100% بدون ملفات خارجية",
                 bg="#1e293b", fg="#94a3b8", font=("Segoe UI", 8), justify="center").pack(side="bottom", pady=14)

        self.notebook = ttk.Notebook(container)
        self.notebook.pack(side="right", fill="both", expand=True, padx=12, pady=12)

        self.tab_overview = tk.Frame(self.notebook, bg="white", padx=18, pady=14)
        self.tab_components = tk.Frame(self.notebook, bg="white", padx=14, pady=14)
        self.tab_calculators = tk.Frame(self.notebook, bg="white", padx=18, pady=16)

        self.notebook.add(self.tab_overview, text="  نظرة عامة ومخطط الربط  ")
        self.notebook.add(self.tab_components, text="  المكونات والمواصفات (تفصيلي)  ")
        self.notebook.add(self.tab_calculators, text="  الحاسبات الهندسية (BOQ Sizing)  ")

        self._build_overview_tab()
        self._build_components_tab()
        self._build_calculators_tab()

    # ---------------- TAB 1: Overview & Built-in Visual Diagram ----------------
    def _build_overview_tab(self):
        self.ov_title = tk.Label(self.tab_overview, text="", bg="white", fg="#0f172a",
                                 font=("Segoe UI", 17, "bold"), anchor="w")
        self.ov_title.pack(fill="x", pady=(0, 4))

        self.ov_desc = tk.Label(self.tab_overview, text="", bg="white", fg="#334155",
                                font=("Segoe UI", 10), justify="left", wraplength=920, anchor="w")
        self.ov_desc.pack(fill="x", pady=(0, 10))

        sf_box = tk.LabelFrame(self.tab_overview, text=" مسار الإشارة والربط الهندسي (Signal Flow) ",
                               bg="#f8fafc", fg="#0f172a", font=("Segoe UI", 9, "bold"), padx=12, pady=8)
        sf_box.pack(fill="x", pady=(0, 10))
        self.ov_flow = tk.Label(sf_box, text="", bg="#f8fafc", fg="#1e40af",
                                font=("Consolas", 10, "bold"), justify="left", wraplength=920, anchor="w")
        self.ov_flow.pack(fill="x")

        # Built-in Canvas Diagram (guaranteed visible!)
        self.diag_frame = tk.Frame(self.tab_overview, bg="#f8fafc", bd=1, relief="solid")
        self.diag_frame.pack(fill="both", expand=True, pady=(0, 10))

        self.diag_canvas = tk.Canvas(self.diag_frame, bg="#f8fafc", highlightthickness=0)
        self.diag_canvas.pack(fill="both", expand=True)
        self.diag_canvas.bind("<Configure>", self._on_canvas_resize)

        meta = tk.Frame(self.tab_overview, bg="#f1f5f9", padx=14, pady=9)
        meta.pack(fill="x")
        self.ov_standards = tk.Label(meta, text="", bg="#f1f5f9", fg="#0f172a",
                                     font=("Segoe UI", 9, "bold"), anchor="w")
        self.ov_standards.pack(fill="x", pady=(0, 2))
        self.ov_brands = tk.Label(meta, text="", bg="#f1f5f9", fg="#475569",
                                  font=("Segoe UI", 9), anchor="w")
        self.ov_brands.pack(fill="x")

    def _on_canvas_resize(self, event):
        sys_data = SYSTEMS_DATA[self.current_idx]
        draw_system_diagram(self.diag_canvas, sys_data["id"], event.width, event.height)

    # ---------------- TAB 2: Detailed Components ----------------
    def _build_components_tab(self):
        top_frame = tk.Frame(self.tab_components, bg="white")
        top_frame.pack(fill="both", expand=True)

        tk.Label(top_frame, text="اختر أي قطعة من الجدول لعرض كامل مواصفاتها الفنية، طريقة الربط، نصيحة التسعير، والأخطاء الشائعة:",
                 bg="white", fg="#475569", font=("Segoe UI", 9), anchor="w").pack(fill="x", pady=(0, 6))

        tbl_wrap = tk.Frame(top_frame, bg="white")
        tbl_wrap.pack(fill="both", expand=True)

        self.comp_tree = ttk.Treeview(tbl_wrap, columns=("name", "role"), show="headings", height=9)
        self.comp_tree.heading("name", text="القطعة / المكون")
        self.comp_tree.heading("role", text="ملخص الوظيفة داخل النظام")
        self.comp_tree.column("name", width=310, anchor="w")
        self.comp_tree.column("role", width=620, anchor="w")

        vsb = ttk.Scrollbar(tbl_wrap, orient="vertical", command=self.comp_tree.yview)
        self.comp_tree.configure(yscrollcommand=vsb.set)
        self.comp_tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        self.comp_tree.bind("<<TreeviewSelect>>", self._on_component_select)

        det_frame = tk.LabelFrame(self.tab_components, text=" البطاقة الفنية التفصيلية للقطعة المحددة ",
                                  bg="#f8fafc", fg="#0f172a", font=("Segoe UI", 10, "bold"), padx=14, pady=12)
        det_frame.pack(fill="x", pady=(12, 0))

        self.det_name = tk.Label(det_frame, text="", bg="#f8fafc", fg="#1d4ed8",
                                 font=("Segoe UI", 12, "bold"), anchor="w")
        self.det_name.pack(fill="x", pady=(0, 6))

        self.det_fields = {}
        labels = [
            ("role", "الوظيفة الهندسية:"),
            ("specs", "المواصفات الفنية الأساسية:"),
            ("connection", "طريقة التوصيل والربط:"),
            ("boq_note", "ملاحظة التسعير (BOQ):"),
            ("pitfall", "خطأ شائع يجب تجنبه:"),
        ]
        for key, title in labels:
            row = tk.Frame(det_frame, bg="#f8fafc")
            row.pack(fill="x", pady=2)
            tk.Label(row, text=title, width=22, anchor="w", bg="#f8fafc", fg="#0f172a",
                     font=("Segoe UI", 9, "bold")).pack(side="left", anchor="n")
            lbl = tk.Label(row, text="", bg="#f8fafc", fg="#334155", font=("Segoe UI", 9),
                           justify="left", wraplength=740, anchor="w")
            lbl.pack(side="left", fill="x", expand=True)
            self.det_fields[key] = lbl

    # ---------------- TAB 3: Engineering Calculators ----------------
    def _build_calculators_tab(self):
        tk.Label(self.tab_calculators, text="حاسبات سريعة وموثوقة لتقدير الكميات والقدرات أثناء إعداد الـ BOQ:",
                 bg="white", fg="#0f172a", font=("Segoe UI", 11, "bold"), anchor="w").pack(fill="x", pady=(0, 12))

        grid = tk.Frame(self.tab_calculators, bg="white")
        grid.pack(fill="both", expand=True)

        f_cctv = tk.LabelFrame(grid, text=" 1. حاسبة سعة تخزين كاميرات المراقبة (CCTV Storage) ",
                               bg="#f8fafc", fg="#1d4ed8", font=("Segoe UI", 9, "bold"), padx=12, pady=10)
        f_cctv.grid(row=0, column=0, sticky="nsew", padx=6, pady=6)
        self.c_cams = self._add_calc_row(f_cctv, "عدد الكاميرات:", "16", 0)
        self.c_mbps = self._add_calc_row(f_cctv, "معدل البت لكل كاميرا (Mbps):", "4", 1)
        self.c_days = self._add_calc_row(f_cctv, "عدد أيام التسجيل:", "30", 2)
        self.c_res = tk.Label(f_cctv, text="النتيجة: —", bg="#dbeafe", fg="#1e3a8a",
                              font=("Segoe UI", 9, "bold"), pady=6, padx=8)
        self.c_res.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        tk.Button(f_cctv, text="احسب السعة (TB)", bg="#1d4ed8", fg="white", relief="flat",
                  font=("Segoe UI", 9, "bold"), pady=5, command=self._calc_cctv).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        f_pa = tk.LabelFrame(grid, text=" 2. حاسبة قدرة مضخم الصوت (PA Amplifier) ",
                             bg="#f8fafc", fg="#b45309", font=("Segoe UI", 9, "bold"), padx=12, pady=10)
        f_pa.grid(row=0, column=1, sticky="nsew", padx=6, pady=6)
        self.p_cnt = self._add_calc_row(f_pa, "عدد السماعات في المنطقة:", "20", 0)
        self.p_watt = self._add_calc_row(f_pa, "قدرة كل سماعة (Watt):", "6", 1)
        self.p_margin = self._add_calc_row(f_pa, "هامش الأمان (%):", "25", 2)
        self.p_res = tk.Label(f_pa, text="النتيجة: —", bg="#fef3c7", fg="#78350f",
                              font=("Segoe UI", 9, "bold"), pady=6, padx=8)
        self.p_res.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        tk.Button(f_pa, text="احسب قدرة الأمبليفاير", bg="#b45309", fg="white", relief="flat",
                  font=("Segoe UI", 9, "bold"), pady=5, command=self._calc_pa).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        f_poe = tk.LabelFrame(grid, text=" 3. حاسبة استهلاك الطاقة (PoE Budget) ",
                              bg="#f8fafc", fg="#0f766e", font=("Segoe UI", 9, "bold"), padx=12, pady=10)
        f_poe.grid(row=1, column=0, sticky="nsew", padx=6, pady=6)
        self.poe_cnt = self._add_calc_row(f_poe, "عدد الأجهزة (APs / Cams / IP Phones):", "18", 0)
        self.poe_w = self._add_calc_row(f_poe, "متوسط استهلاك الجهاز (Watt):", "12", 1)
        self.poe_m = self._add_calc_row(f_poe, "نسبة الاحتياطي (%):", "20", 2)
        self.poe_res = tk.Label(f_poe, text="النتيجة: —", bg="#ccfbf1", fg="#134e4a",
                                font=("Segoe UI", 9, "bold"), pady=6, padx=8)
        self.poe_res.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        tk.Button(f_poe, text="احسب PoE Budget", bg="#0f766e", fg="white", relief="flat",
                  font=("Segoe UI", 9, "bold"), pady=5, command=self._calc_poe).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        f_cab = tk.LabelFrame(grid, text=" 4. حاسبة بكرات الكابلات والهالك (Cat6 / Cat6A) ",
                              bg="#f8fafc", fg="#047857", font=("Segoe UI", 9, "bold"), padx=12, pady=10)
        f_cab.grid(row=1, column=1, sticky="nsew", padx=6, pady=6)
        self.cb_pts = self._add_calc_row(f_cab, "عدد نقاط الشبكة (Outlets):", "40", 0)
        self.cb_avg = self._add_calc_row(f_cab, "متوسط طول النقطة (متر):", "35", 1)
        self.cb_waste = self._add_calc_row(f_cab, "نسبة الهالك (%):", "15", 2)
        self.cb_res = tk.Label(f_cab, text="النتيجة: —", bg="#d1fae5", fg="#064e3b",
                               font=("Segoe UI", 9, "bold"), pady=6, padx=8)
        self.cb_res.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        tk.Button(f_cab, text="احسب الأمتار والبكرات (305م)", bg="#047857", fg="white", relief="flat",
                  font=("Segoe UI", 9, "bold"), pady=5, command=self._calc_cable).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0))

        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

    def _add_calc_row(self, parent, label_txt, default, row):
        tk.Label(parent, text=label_txt, bg="#f8fafc", fg="#1e293b", font=("Segoe UI", 9), anchor="w").grid(row=row, column=0, sticky="w", pady=4)
        var = tk.StringVar(value=default)
        tk.Entry(parent, textvariable=var, width=12, font=("Segoe UI", 9), justify="center").grid(row=row, column=1, sticky="e", pady=4)
        return var

    def _calc_cctv(self):
        try:
            cams = float(self.c_cams.get())
            mbps = float(self.c_mbps.get())
            days = float(self.c_days.get())
            tb_decimal = (cams * mbps * 86400 * days) / (8 * 1_000_000)
            self.c_res.config(text=f"السعة المطلوبة ≈ {tb_decimal:.2f} TB  (موصى به: {math.ceil(tb_decimal * 1.1)} TB مع هامش 10%)")
        except ValueError:
            messagebox.showerror("خطأ", "أدخل أرقاماً صحيحة فقط.")

    def _calc_pa(self):
        try:
            cnt = float(self.p_cnt.get())
            w = float(self.p_watt.get())
            m = float(self.p_margin.get())
            raw = cnt * w
            rec = raw * (1 + m / 100.0)
            self.p_res.config(text=f"الحمل الفعلي: {raw:.0f}W  |  الأمبليفاير الموصى به ≥ {rec:.0f}W")
        except ValueError:
            messagebox.showerror("خطأ", "أدخل أرقاماً صحيحة فقط.")

    def _calc_poe(self):
        try:
            cnt = float(self.poe_cnt.get())
            w = float(self.poe_w.get())
            m = float(self.poe_m.get())
            raw = cnt * w
            rec = raw * (1 + m / 100.0)
            self.poe_res.config(text=f"الاستهلاك الفعلي: {raw:.0f}W  |  PoE Budget المطلوب ≥ {rec:.0f}W")
        except ValueError:
            messagebox.showerror("خطأ", "أدخل أرقاماً صحيحة فقط.")

    def _calc_cable(self):
        try:
            pts = float(self.cb_pts.get())
            avg = float(self.cb_avg.get())
            wst = float(self.cb_waste.get())
            total_m = pts * avg * (1 + wst / 100.0)
            boxes = math.ceil(total_m / 305.0)
            self.cb_res.config(text=f"الإجمالي: {total_m:.0f} متر  |  عدد البكرات (305م): {boxes} بكرة")
        except ValueError:
            messagebox.showerror("خطأ", "أدخل أرقاماً صحيحة فقط.")

    # ---------------- Selection & Filtering ----------------
    def select_system(self, idx):
        self.current_idx = idx
        sys_data = SYSTEMS_DATA[idx]

        for i, btn in enumerate(self.nav_buttons):
            if i == idx:
                btn.config(bg=sys_data["color"], fg="white")
            else:
                btn.config(bg="#1e293b", fg="#e2e8f0")

        self.ov_title.config(text=sys_data["name"], fg=sys_data["color"])
        self.ov_desc.config(text=sys_data["overview"])
        self.ov_flow.config(text=sys_data["signal_flow"])
        self.ov_standards.config(text=f"المعايير القياسية: {sys_data['standards']}")
        self.ov_brands.config(text=f"أشهر الماركات: {sys_data['brands']}")

        # Redraw built-in interactive diagram immediately
        self.update_idletasks()
        cw = self.diag_canvas.winfo_width()
        ch = self.diag_canvas.winfo_height()
        draw_system_diagram(self.diag_canvas, sys_data["id"], max(cw, 700), max(ch, 260))

        self._refresh_components_table()

    def _refresh_components_table(self):
        sys_data = SYSTEMS_DATA[self.current_idx]
        q = self.search_var.get().strip().lower()

        self.comp_tree.delete(*self.comp_tree.get_children())
        self.filtered_comps = []
        for comp in sys_data["components"]:
            blob = f"{comp['name']} {comp['role']} {comp['specs']} {comp['boq_note']}".lower()
            if not q or q in blob:
                self.filtered_comps.append(comp)
                self.comp_tree.insert("", "end", values=(comp["name"], comp["role"]))

        if self.filtered_comps:
            first_id = self.comp_tree.get_children()[0]
            self.comp_tree.selection_set(first_id)
            self._show_component_detail(self.filtered_comps[0])
        else:
            self.det_name.config(text="لا توجد نتائج مطابقة للبحث")
            for k in self.det_fields:
                self.det_fields[k].config(text="—")

    def _on_component_select(self, _event=None):
        sel = self.comp_tree.selection()
        if not sel:
            return
        idx = self.comp_tree.index(sel[0])
        if 0 <= idx < len(self.filtered_comps):
            self._show_component_detail(self.filtered_comps[idx])

    def _show_component_detail(self, comp):
        color = SYSTEMS_DATA[self.current_idx]["color"]
        self.det_name.config(text=comp["name"], fg=color)
        for key in ("role", "specs", "connection", "boq_note", "pitfall"):
            self.det_fields[key].config(text=comp[key])


if __name__ == "__main__":
    app = ELVProApp()
    app.mainloop()
