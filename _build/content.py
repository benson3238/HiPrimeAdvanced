"""CHONEX V2.4. Shared, approved multilingual content and B09 contact copy."""
EMAIL = "benson@worldwidetw.com"   # B09：Benson 指定暫用信箱
LINE_URL = "https://line.me/ti/p/eM1nKwsBaR"
MEDIA_URL = "https://www.ctee.com.tw/news/20260312701411-431202"
HIPRADV_URL = "https://hipradv.com/"
SITE = "https://cnxpwr.com"
UPDATED = "2026-12-14"
PAGE_UPDATED = dict.fromkeys(('home','about','products','technology','applications','news','charging','contact'), '2026-12-18')
PAGE_UPDATED['uav-power'] = '2026-12-16'

# B03：Benson 於 2026-12-14 確認。最大輸出持續時間尚待確認。
GENERATOR_MODEL = "H-3"
GENERATOR_CONTINUOUS = "2.6 kW"
GENERATOR_MAXIMUM = "3.0 kW"
# B03 第二、三批：Benson 於 2026-12-14 確認雙電壓可同時輸出。本體重量為約值。
GENERATOR_AC_VOLTAGE = "110 V / 220 V"
GENERATOR_FREQUENCY = "60 Hz"
GENERATOR_APPROX_WEIGHT = "40 kg"

PRODUCTS = ["generator","microgrid","rental","charging","motor","uav-power"]
PAGES = ["home","about","products","technology",*PRODUCTS,"applications","news","contact","privacy"]
SLUG = {k: k + "/" if k != "home" else "" for k in PAGES}

LANGS = {'zh': {'prefix': '', 'html': 'zh-TW', 'hreflang': 'zh-TW', 'label': '繁中', 'og': 'zh_TW'},
 'en': {'prefix': 'en/', 'html': 'en', 'hreflang': 'en', 'label': 'EN', 'og': 'en_US'},
 'ja': {'prefix': 'jp/', 'html': 'ja', 'hreflang': 'ja', 'label': '日本語', 'og': 'ja_JP'}}
BREADCRUMB = {'zh': '頁面導覽', 'en': 'Breadcrumb', 'ja': 'パンくずリスト'}
NOT_FOUND = {'zh': ('找不到這個頁面', '回到首頁'), 'en': ('Page not found', 'Back to home'), 'ja': ('ページが見つかりません', 'ホームへ戻る')}

T = {}
T["zh"] = {'brand_sub': '崇瀚動能',
 'company': '崇瀚動能科技股份有限公司',
 'location': '台灣台南',
 'skip': '跳至主要內容',
 'menu': '選單',
 'cta': '技術詢價',
 'lang_aria': '語言',
 'learn': '查看產品頁',
 'back_products': '所有產品',
 'home_crumb': '首頁',
 'products_crumb': '產品',
 'spec_pending': '正式規格確認中，可透過技術詢價索取最新資料。',
 'ask_product': '詢問此產品',
 'foot_products': '產品',
 'foot_company': '公司',
 'privacy': '隱私權政策',
 'line': 'LINE 官方帳號',
 'rights': '保留所有權利。',
 'export_note': '本產品主要面向民用及工業應用。跨境供應須依適用的出口管制及相關法規進行審查。',
 'h2_note': '海外供應的氫氣儲存設備、供氣介面及交付範圍，將依目的地法規、客戶現場條件及產品相容性進行個別評估。',
 'pages': {'contact': {'title': '技術詢價｜崇瀚動能 CHONEX',
                       'desc': '向崇瀚動能詢問氫燃料電池發電機、氫能微電網、無人機氫燃料電池動力模組與無人機馬達，支援中文、英文、日文。',
                       'lead': '請填寫以下資料，並在您的郵件程式中寄出詢價信。我們將儘速與您聯繫。',
                       'f_company': '公司名稱',
                       'f_country': '國家／地區',
                       'f_name': '聯絡人',
                       'f_email': 'Email',
                       'f_product': '有興趣的產品',
                       'f_purpose': '聯絡目的（至少一項）',
                       'f_message': '需求說明（功率、用途、時程等）',
                       'f_when': '預計採購時間',
                       'f_qty': '預計需求數量',
                       'f_phone': '電話',
                       'required': '必填',
                       'optional': '選填',
                       'choose': '請選擇',
                       'product_other': '其他／尚未確定',
                       'purposes': {'quote': '產品詢價',
                                    'datasheet': '索取技術規格書',
                                    'evaluation': '系統與專案評估',
                                    'partner': '代理及商業合作',
                                    'other': '其他需求'},
                       'submit': '開啟郵件程式',
                       'how': '按下按鈕後，請在郵件程式中確認內容並按「傳送」。若郵件程式未開啟，請直接寄信至 {email}。',
                       'err_purpose': '請至少選擇一項聯絡目的。',
                       'consent': '寄出詢價信即表示您已閱讀我們的{policy}。',
                       'side_h': '其他聯絡方式',
                       'side_email': 'Email',
                       'side_line': 'LINE（中文）',
                       'side_tz': '時區',
                       'side_tz_v': 'UTC+8（台灣）',
                       'side_lang': '支援語言',
                       'side_lang_v': '中文・English・日本語',
                       'mail_subject': '【技術詢價】{product}'},
           'privacy': {'title': '隱私權政策｜崇瀚動能 CHONEX',
                       'desc': '崇瀚動能科技股份有限公司隱私權政策：說明本網站蒐集與使用個人資料的方式。',
                       'updated': '最後更新：2026-12-14',
                       'sections': [('蒐集的資料',
                                     '當您透過 Email、LINE 或本網站的詢價頁與我們聯繫時，我們會取得您主動提供的資料，例如公司名稱、國家、聯絡人、Email、電話與需求內容。'),
                                    ('使用目的', '這些資料僅用於回覆您的詢問、提供產品與技術資訊、報價及後續業務聯繫。'),
                                    ('線上詢價',
                                     '若您選擇線上送出，我們會透過 Cloudflare Turnstile 驗證瀏覽器及網路資訊，防止濫用。驗證通過後，崇瀚動能使用 Google '
                                     '服務保存詢價內容及編號，供負責人員處理、回覆與追蹤。您也可以使用電子郵件聯繫我們。'),
                                    ('網站統計', '本網站使用 Cloudflare 提供的網站流量統計，用於了解整體瀏覽情形，不用於辨識個人。'),
                                    ('保存與保護',
                                     '詢價資料自案件結案日起保留兩年，期滿後由管理人審查並刪除。交易紀錄及依法須留存的資料另行管理。只有負責人員可以存取您的資料，我們不會出售個人資料。'),
                                    ('您的權利',
                                     '依中華民國個人資料保護法，您可以要求查詢、閱覽、更正、停止使用或刪除您的個人資料，請來信 benson@worldwidetw.com。'),
                                    ('政策更新', '本政策如有修改，將於本頁公布更新日期。')]},
           'generator': {'model': ('型號', 'H-3'),
                         'power': [('額定連續輸出功率', GENERATOR_CONTINUOUS), ('最大輸出功率', GENERATOR_MAXIMUM)],
                         'ac': [('交流輸出電壓', GENERATOR_AC_VOLTAGE), ('雙電壓輸出', '可同時輸出'), ('輸出頻率', GENERATOR_FREQUENCY)],
                         'weight': ('本體重量', '約 40 kg'),
                         'runtime': '符合運轉條件下，以額定連續輸出功率 2.6 kW 運轉時，可持續供電至氫氣耗盡。',
                         'spec_pending': '外觀尺寸、最大輸出持續時間及實測運轉時數與條件仍在確認中。歡迎索取最新技術資料。'}},
 'ac_short': 'H-3 採用 PEM 氫燃料電池，可同時輸出 110 V / 220 V 交流電，頻率為 60 Hz。',
 'events': [('2026-05-13',
             '日本 REALIZE 株式會社社長來訪',
             '日本 REALIZE 株式會社社長率團來訪，現場展示氫能發電機、氫能無人機與無人機馬達，並就氫能技術與市場進行交流。',
             None),
            ('2026-03-12',
             '氫能多軸無人機完成實機試飛',
             '團隊自主開發整合的氫能多軸無人機完成實機試飛，相關成果獲工商時報報導。',
             ('閱讀工商時報報導', 'https://www.ctee.com.tw/news/20260312701411-431202')),
            ('2026-02-18', '無人機馬達於日本京都展會展示', '無人機馬達系列於日本京都展會進行實機運轉展示，與國際買家交流。', None)]}

T["en"] = {'brand_sub': '崇瀚動能',
 'company': 'CHONEX (崇瀚動能科技股份有限公司)',
 'location': 'Tainan, Taiwan',
 'skip': 'Skip to main content',
 'menu': 'Menu',
 'cta': 'Technical Inquiry',
 'lang_aria': 'Language',
 'learn': 'View product',
 'back_products': 'All products',
 'home_crumb': 'Home',
 'products_crumb': 'Products',
 'spec_pending': 'Specifications are under review. Please contact us for the latest technical information.',
 'ask_product': 'Ask about this product',
 'foot_products': 'Products',
 'foot_company': 'Company',
 'privacy': 'Privacy Policy',
 'line': 'LINE (Chinese)',
 'rights': 'All rights reserved.',
 'export_note': 'Designed for civilian and industrial applications. International supply is subject to applicable '
                'export control and regulatory requirements.',
 'h2_note': 'Hydrogen storage equipment, gas supply interfaces and the scope of international delivery are '
            'evaluated according to local regulations, site conditions and product compatibility.',
 'pages': {'contact': {'title': 'Technical Inquiry | CHONEX',
                       'desc': 'Contact CHONEX about hydrogen fuel cell generators, hydrogen microgrids, UAV fuel '
                               'cell power modules and UAV motors. We respond in Chinese, English and Japanese.',
                       'lead': 'Complete the form and send the inquiry from your email app. We will contact you '
                               'as soon as possible.',
                       'f_company': 'Company',
                       'f_country': 'Country / Region',
                       'f_name': 'Contact person',
                       'f_email': 'Email',
                       'f_product': 'Product of interest',
                       'f_purpose': 'Purpose (select at least one)',
                       'f_message': 'Requirements (power, application, timeline, etc.)',
                       'f_when': 'Planned purchase date',
                       'f_qty': 'Expected quantity',
                       'f_phone': 'Phone',
                       'required': 'Required',
                       'optional': 'Optional',
                       'choose': 'Please select',
                       'product_other': 'Other / not decided',
                       'purposes': {'quote': 'Request a Quotation',
                                    'datasheet': 'Request a Technical Datasheet',
                                    'evaluation': 'Request a System Evaluation',
                                    'partner': 'Distribution & Business Partnership',
                                    'other': 'Other Inquiry'},
                       'submit': 'Open email app',
                       'how': 'Review the draft in your email app and select Send. If the app does not open, '
                              'email us directly at {email}.',
                       'err_purpose': 'Please select at least one purpose.',
                       'consent': 'By sending your inquiry, you confirm that you have read our {policy}.',
                       'side_h': 'Other ways to reach us',
                       'side_email': 'Email',
                       'side_line': 'LINE (Chinese)',
                       'side_tz': 'Time zone',
                       'side_tz_v': 'UTC+8 (Taiwan)',
                       'side_lang': 'Languages',
                       'side_lang_v': '中文 · English · 日本語',
                       'mail_subject': '[Technical Inquiry] {product}'},
           'privacy': {'title': 'Privacy Policy | CHONEX',
                       'desc': 'Privacy policy of CHONEX (崇瀚動能科技股份有限公司): how this website collects and uses '
                               'personal data.',
                       'updated': 'Last updated: 2026-12-14',
                       'sections': [('Data we collect',
                                     'When you contact us by email, LINE or the inquiry page of this website, we '
                                     'receive the information you choose to provide, such as company name, '
                                     'country, contact person, email, phone and your requirements.'),
                                    ('How we use it',
                                     'We use this information only to answer your inquiry, provide product and '
                                     'technical information, prepare quotations and follow up on business.'),
                                    ('Online inquiries',
                                     'When you submit online, Cloudflare Turnstile checks browser and network '
                                     'information to prevent abuse. After verification, CHONEX uses Google '
                                     'services to store the inquiry and its reference number so authorized staff '
                                     'can respond and follow up. You may also contact us by email.'),
                                    ('Website statistics',
                                     "This website uses Cloudflare's traffic statistics to understand overall "
                                     'visits. It is not used to identify individuals.'),
                                    ('Retention and protection',
                                     'We retain inquiry data for two years after we close your inquiry. Our '
                                     'administrator then reviews and deletes the data. We manage transaction '
                                     'records and records subject to legal retention requirements separately. '
                                     'Only authorized staff can access your information. We do not sell personal '
                                     'data.'),
                                    ('Your rights',
                                     "Under Taiwan's Personal Data Protection Act you may request access to, "
                                     'correction of, suspension of use of, or deletion of your personal data by '
                                     'emailing benson@worldwidetw.com.'),
                                    ('Changes',
                                     'If this policy changes, the update date on this page will be revised.')]},
           'generator': {'model': ('Model', 'H-3'),
                         'power': [('Rated continuous output', GENERATOR_CONTINUOUS), ('Maximum output', GENERATOR_MAXIMUM)],
                         'ac': [('AC output voltage', GENERATOR_AC_VOLTAGE),
                                ('Dual-voltage output', 'Simultaneous'),
                                ('Output frequency', GENERATOR_FREQUENCY)],
                         'weight': ('Unit weight', 'Approx. 40 kg'),
                         'runtime': 'Under suitable operating conditions, at the rated continuous output of 2.6 kW, the generator can run until the '
                                    'hydrogen supply is depleted.',
                         'spec_pending': 'Dimensions, duration at maximum output, measured run times and test '
                                         'conditions are under review.'}},
 'ac_short': 'The H-3 PEM fuel cell generator provides simultaneous 110 V / 220 V AC output at 60 Hz.',
 'events': [('2026-05-13',
             'Visit by the President of REALIZE Corporation (Japan)',
             'A delegation led by the President of REALIZE Corporation visited CHONEX. We demonstrated hydrogen '
             'fuel cell generators, a hydrogen-powered UAV and UAV motors, and exchanged views on hydrogen '
             'technology and markets.',
             None),
            ('2026-03-12',
             'Hydrogen-powered multirotor UAV completes test flight',
             'The Commercial Times reported on the test flight of the hydrogen-powered multirotor UAV developed '
             'by our team.',
             ('Read the Commercial Times article (in Chinese)',
              'https://www.ctee.com.tw/news/20260312701411-431202')),
            ('2026-02-18',
             'UAV motors demonstrated in Kyoto, Japan',
             'We demonstrated our UAV motors at an exhibition in Kyoto, Japan, and discussed them with '
             'international buyers.',
             None)]}

T["ja"] = {'brand_sub': '崇瀚動能',
 'company': '崇瀚動能科技股份有限公司（CHONEX）',
 'location': '台湾・台南',
 'skip': '本文へスキップ',
 'menu': 'メニュー',
 'cta': '技術相談・お問い合わせ',
 'lang_aria': '言語',
 'learn': '製品ページへ',
 'back_products': '製品一覧',
 'home_crumb': 'ホーム',
 'products_crumb': '製品',
 'spec_pending': '正式な仕様は現在確認中です。最新の資料はお問い合わせフォームからご請求ください。',
 'ask_product': 'この製品について問い合わせる',
 'foot_products': '製品',
 'foot_company': '会社',
 'privacy': 'プライバシーポリシー',
 'line': 'LINE（中国語）',
 'rights': 'All rights reserved.',
 'export_note': '民生・産業用途を主な対象としています。海外への供給については、適用される輸出管理法令および関連規制に基づき確認いたします。',
 'h2_note': '海外向けの水素貯蔵設備、ガス供給インターフェースおよび納入範囲については、現地法令、設置条件、製品との適合性に基づき個別に検討いたします。',
 'pages': {'contact': {'title': '技術相談・お問い合わせ｜崇瀚動能 CHONEX',
                       'desc': '水素燃料電池発電機、水素マイクログリッド、ドローン用燃料電池電源ユニット、ドローン用モーターに関するご相談・資料請求。日本語で対応します。',
                       'lead': '以下のフォームにご記入のうえ、メールソフトから送信してください。担当者よりできるだけ早くご連絡いたします。',
                       'f_company': '会社名',
                       'f_country': '国・地域',
                       'f_name': 'ご担当者名',
                       'f_email': 'メールアドレス',
                       'f_product': 'ご希望の製品',
                       'f_purpose': 'お問い合わせの目的（1つ以上選択）',
                       'f_message': 'ご要望（出力、用途、時期など）',
                       'f_when': '導入予定時期',
                       'f_qty': '予定数量',
                       'f_phone': '電話番号',
                       'required': '必須',
                       'optional': '任意',
                       'choose': '選択してください',
                       'product_other': 'その他・未定',
                       'purposes': {'quote': 'お見積り依頼',
                                    'datasheet': '製品仕様書・資料請求',
                                    'evaluation': 'システム導入・技術相談',
                                    'partner': '販売代理・業務提携',
                                    'other': 'その他のお問い合わせ'},
                       'submit': 'メールソフトを開く',
                       'how': 'メールソフトで下書きの内容を確認し、送信してください。メールソフトが開かない場合は、{email} まで直接ご連絡ください。',
                       'err_purpose': 'お問い合わせの目的を1つ以上選択してください。',
                       'consent': 'メールの送信をもって、当社の{policy}をお読みいただいたものとします。',
                       'side_h': 'その他の連絡方法',
                       'side_email': 'メール',
                       'side_line': 'LINE（中国語）',
                       'side_tz': '時間帯',
                       'side_tz_v': 'UTC+8（台湾）',
                       'side_lang': '対応言語',
                       'side_lang_v': '中文・English・日本語',
                       'mail_subject': '【技術相談】{product}'},
           'privacy': {'title': 'プライバシーポリシー｜崇瀚動能 CHONEX',
                       'desc': '崇瀚動能科技股份有限公司（CHONEX）のプライバシーポリシー。本サイトにおける個人情報の取得と利用について。',
                       'updated': '最終更新：2026-12-14',
                       'sections': [('取得する情報',
                                     'メール、LINE、または本サイトのお問い合わせページからご連絡いただいた際に、会社名、国、ご担当者名、メールアドレス、電話番号、ご要望など、お客様ご自身が提供された情報を取得します。'),
                                    ('利用目的', 'お問い合わせへの回答、製品・技術情報の提供、お見積り、およびその後の業務連絡のためにのみ利用します。'),
                                    ('オンラインでのお問い合わせ',
                                     'オンライン送信時は、不正利用を防ぐため Cloudflare Turnstile がブラウザとネットワークの情報を確認します。認証後、当社は '
                                     'Google のサービスにお問い合わせ内容と受付番号を保存し、担当者が回答とその後のご連絡に利用します。メールでもお問い合わせいただけます。'),
                                    ('アクセス統計', '本サイトでは、全体の閲覧状況を把握するためにCloudflareのアクセス統計を利用しています。個人の特定には利用しません。'),
                                    ('保管と保護',
                                     'お問い合わせの対応が完了した日から2年間、関連情報を保管します。期間満了後、管理責任者が確認のうえ削除します。取引記録および法令により保存が必要な情報は別途管理します。アクセスは担当者に限定し、個人情報を販売することはありません。'),
                                    ('お客様の権利',
                                     '台湾の個人情報保護法に基づき、ご自身の個人情報の照会、閲覧、訂正、利用停止、削除をご請求いただけます。benson@worldwidetw.com '
                                     'までご連絡ください。'),
                                    ('改定', '本ポリシーを改定した場合は、本ページの更新日を変更します。')]},
           'generator': {'model': ('型式', 'H-3'),
                         'power': [('連続定格出力', GENERATOR_CONTINUOUS), ('最大出力', GENERATOR_MAXIMUM)],
                         'ac': [('交流出力電圧', GENERATOR_AC_VOLTAGE), ('同時出力', '対応'), ('出力周波数', GENERATOR_FREQUENCY)],
                         'weight': ('本体質量', '約 40 kg'),
                         'runtime': '運転条件を満たす場合、連続定格出力 2.6 kW で、水素がなくなるまで連続運転できます。',
                         'spec_pending': '外形寸法、最大出力の持続時間、試験条件ごとの運転時間は現在確認中です。最新の資料はお問い合わせフォームからご請求ください。'}},
 'ac_short': 'H-3 は固体高分子形燃料電池（PEFC）を採用し、交流 110 V / 220 V（60 Hz）を同時に出力できます。',
 'events': [('2026-05-13',
             'REALIZE株式会社社長がご来訪',
             'REALIZE株式会社社長をはじめとする視察団がご来訪。水素燃料電池発電機、水素ドローン、ドローン用モーターを実機で紹介し、水素技術と市場について意見交換を行いました。',
             None),
            ('2026-03-12',
             'マルチローター型水素ドローンが試験飛行を完了',
             '自社で開発・統合したマルチローター型水素ドローンが実機試験飛行を完了し、工商時報（中国語）で報道されました。',
             ('工商時報の記事を読む', 'https://www.ctee.com.tw/news/20260312701411-431202')),
            ('2026-02-18', '京都の展示会でドローン用モーターを展示', '京都の展示会でドローン用モーターの実演を行い、海外のバイヤーと意見を交わしました。', None)]}

# Keep translations side by side. Columns are zh-TW / en / ja.
BRAND = 'Hydrogen Power. Engineered for the Real World.'
MEDIA = dict(zip(PRODUCTS, ['generator','hydrogen-microgrid-cabinet','expo','charging','motor','x8']))
MEDIA.update(about='hydrogen-powertrain-testbench', news='expo', applications='uav-flight-secondary')
LABEL = {
    'generator':'Hydrogen Fuel Cell Generators',
    'microgrid':'Hydrogen Microgrid Solutions',
    'rental':'Hydrogen Power Rental',
    'charging':'Mobile Hydrogen Charging Station',
    'motor':'UAV Brushless Motors',
    'uav-power':'Hydrogen Power Unit — HPU',
}
def row(key, zh, en, ja):
    for lang, value in zip(('zh','en','ja'), (zh,en,ja)):
        T[lang][key] = value

row('headline','從地面到天空，|讓氫能成為|真正可用的力量。','Hydrogen Power. |Engineered for |the Real World.','地上から空へ。|水素の力を、|現場で活きる力に。')
row('intro','崇瀚動能以台灣精密製造為基礎，整合氫燃料電池、電力控制、能源管理與動力系統，提供從可攜式發電、工業供電、移動能源到無人機動力的多元解決方案。','Built on precision manufacturing in Taiwan, CHONEX combines fuel cells, power electronics and energy management for portable generators, industrial sites, mobile charging and UAV propulsion.','台湾の精密製造を基盤に、水素燃料電池、電力制御、エネルギー管理を統合。可搬型発電機から産業用電源、移動式充電設備、ドローンの動力まで幅広く対応します。')
row('navtext',['關於我們','產品與解決方案','產業應用','最新消息'],['About','Products & Services','Applications','News'],['会社紹介','製品・ソリューション','用途・業界','ニュース'])
row('explore','探索產品','Explore products','製品を見る')
row('six','產品與解決方案','Products & services','製品・ソリューション')
row('more','查看全部','View all','一覧を見る')
row('illustration','示意圖','Illustration','イメージ')
row('chooser',['氫燃料電池發電機','HC-5000 移動式氫能充電樁','X8 共軸八軸無人機'],['Fuel cell generator','HC-5000 mobile charging station','X8 coaxial octocopter'],['水素燃料電池発電機','HC-5000 移動式充電設備','X8 同軸8ローター機'])
row('alt',['氫燃料電池發電機外觀','戶外氫能微電網機櫃','台北能源展會場','HC-5000 移動式氫能充電樁的黑白機身與透明視窗','無刷馬達組裝情境','X8 共軸八軸氫能無人機正面'],['Fuel cell generator enclosure','Outdoor microgrid cabinets','Energy Taiwan venue','HC-5000 mobile hydrogen charging station with a transparent front panel','Brushless motor assembly illustration','Front view of a hydrogen-powered coaxial X8'],['水素燃料電池発電機の外観','屋外マイクログリッド設備','台湾国際スマートエネルギー展の会場','透明窓のある HC-5000 移動式水素充電ステーション','ブラシレスモーターの組立イメージ','水素を動力とする同軸8ローター機の正面'])
row('names',['氫燃料電池發電機','氫能微電網與客製能源整合','氫能設備租賃服務','HC-5000 5kW 移動式氫能充電樁','無人機無刷馬達','無人機氫燃料電池動力模組'],[('HC-5000 5kW ' + name) if key == 'charging' else name for key, name in LABEL.items()],['水素燃料電池発電機','水素マイクログリッドと個別設計','水素発電設備レンタル','HC-5000 5kW 移動式水素充電ステーション','ドローン用ブラシレスモーター','ドローン用水素燃料電池動力モジュール'])
row('shorts',[
'從小型可攜式設備到大型工業能源需求，提供不同功率級距的氫能發電解決方案。',
'結合氫燃料電池、儲能及能源管理系統，為企業規劃客製化能源供應架構。',
'依照使用期間與用電需求，提供短期、長期及專案型氫能設備租賃評估。',
'HC-5000 讓能源補給設備跟隨工作現場移動，降低對固定充電設施的依賴。',
'提供五款無刷馬達系列，支援多軸無人機、工業載具與客製動力選型。',
'結合氫燃料電池、緩衝電池及電力管理技術，探索無人機長航時動力應用。'],[
'Compare portable and industrial fuel cell generators for work sites and backup power.',
'Plan fuel cell generation, battery storage and energy management around the load at your site.',
'Assess short-term, long-term and project rentals against your schedule and power needs.',
'The HC-5000 brings electric charging to field teams working beyond fixed charging infrastructure.',
'Compare five motor series for multirotor aircraft and industrial platforms.',
'Explore how a fuel cell, a buffer battery and power management work together on longer missions.'],[
'可搬型から産業用まで、負荷と現場に適した水素発電設備を検討します。',
'水素燃料電池、蓄電池、エネルギー管理を組み合わせ、需要に応じた電源構成を設計します。',
'期間と電力需要に合わせ、短期・長期・案件単位でレンタルを検討します。',
'HC-5000 は、固定充電設備のない作業現場に移動式の充電環境を届けます。',
'マルチコプターや産業用機体向けに、5シリーズから動力を選定します。',
'水素燃料電池、バッファー用蓄電池、電力管理を組み合わせ、長時間飛行への応用を検討します。'])
row('taglines',['當電網無法抵達，讓氫能接續電力。','從單一發電設備，進化為完整能源系統。','不必購買設備，也能使用氫能電力。','讓充電設備跟著工作現場移動。','精密製造，從旋轉開始。','讓飛行任務，不再只受限於電池容量。'],['Power where the grid ends.','From one generator to a coordinated energy system.','Access hydrogen power for the time you need it.','Charging that moves with the job.','Precision in every rotation.','Plan flights beyond battery capacity alone.'],['電力網の届かない場所へ、水素の電力を。','単体の発電機から、統合エネルギーシステムへ。','必要な期間だけ、水素の電力を。','現場とともに移動する充電設備。','精密製造は、回転から。','バッテリー容量だけに縛られない飛行へ。'])
row('hpu_intro','結合氫燃料電池、電池緩衝、電力管理及無刷馬達技術，為工業無人機規劃符合任務負載與飛行時間需求的動力系統。','We evaluate fuel cells, battery buffering, power management and brushless motors against each industrial UAV’s payload and flight profile.','水素燃料電池、バッファー用蓄電池、電力管理、ブラシレスモーターを組み合わせ、産業用ドローンの搭載量と飛行条件に合わせて検討します。')
row('apps_h','產業應用','Industry applications','業界別の用途')
row('apps_intro',
    '從工廠備援、工地臨時用電到無人機巡檢，依使用場域比較氫能供電與動力方案。選擇您的場域，查看評估重點和詢價所需資料。',
    'Compare hydrogen power options for factory backup, temporary site power, drone inspections and more. Choose an application to see what to assess and what to send with your inquiry.',
    '工場の予備電源、工事現場の仮設電源、ドローン点検など、用途別に水素発電・動力システムを比較できます。用途を選ぶと、選定のポイントとご相談に必要な情報を確認できます。')
row('charge_feature','燃料電池發電 · 電力轉換 · 充電控制','Fuel cell power · Conversion · Charge control','燃料電池発電・電力変換・充電制御')
row('rental_link','查看租賃方式','Explore rental options','レンタルの詳細')
row('grid_link','查看整合方案','Explore the system','システムの詳細')
row('app_index','選擇使用場域','Choose an application','用途を選ぶ')
row('app_inputs','詢價請提供','For your inquiry','ご相談時にお知らせください')
row('app_consult','洽詢此方案','Discuss this application','この用途について相談する')
row('app_top','回到場域選單','Back to applications','用途一覧に戻る')

# The same stable IDs identify a scenario across languages and its deep links.
APPLICATIONS = {}


def scenario(slug, products, zh, en, ja):
    # Each translation contains the sector, customer question, assessment and input checklist.
    APPLICATIONS[slug] = dict(products=products, zh=zh, en=en, ja=ja)


scenario('manufacturing', ('generator',),
    ('工業製造', '多台設備一起啟動，發電機該怎麼選？',
     '馬達啟動時的功率需求可能高於穩定運轉時。先按啟動順序找出用電高峰，再用常態負載與每班工時評估發電機容量和供氫需求。',
     '設備清單、電壓與相數、啟動電流、同時運轉台數及每班工時。'),
    ('Manufacturing', 'How do you size a generator when several machines start together?',
     'Motors can draw more power at startup than during steady operation. Map the start sequence to identify the peak, then use running loads and shift length to estimate generator capacity and hydrogen needs.',
     'Equipment list, voltage, phase, starting current, units running together and hours per shift.'),
    ('工業・製造', '複数の設備を同時に起動する場合、発電機の容量はどう選ぶ？',
     'モーターの始動時には、定常運転時よりも大きな電力が必要になることがあります。起動順序からピークを把握し、通常の負荷と稼働時間に基づいて発電機の容量と水素の必要量を見積もります。',
     '設備一覧、電圧・相数、始動電流、同時稼働台数、シフトごとの稼働時間。'))
scenario('semiconductors', ('microgrid',),
    ('半導體與高科技產業', '停電時，哪些製程設備需要優先供電？',
     '先區分需持續運轉和可暫停的設備。依各迴路可容許的中斷時間，評估既有備援電源、儲能與氫能發電如何分工。切換表現須依現場測試確認。',
     '關鍵負載清單、配電單線圖、容許中斷時間與目標備援時數。'),
    ('Semiconductors & high tech', 'Which process tools need power first during an outage?',
     'Separate critical tools from equipment that can pause. Use the interruption each circuit can tolerate to plan how existing backup, batteries and fuel cells share the load. Verify transfer performance on site.',
     'Critical loads, single-line diagram, allowable interruption and required backup duration.'),
    ('半導体・先端産業', '停電時にどの製造装置への給電を優先する？',
     '運転を継続する装置と一時停止できる装置を分けます。回路ごとの許容停電時間に応じて、既設の予備電源、蓄電池、水素発電設備の役割を検討します。電源切替時の動作は現地試験で確認します。',
     '重要負荷の一覧、単線結線図、許容停電時間、必要なバックアップ時間。'))
scenario('construction', ('rental',),
    ('營造工程', '工區隨進度移動，臨時用電怎麼安排？',
     '把施工期程分成各工區的用電時段，標出機具同時運轉的時間。再依進出場動線、設備移設與氫氣補給條件，評估分階段租賃。',
     '工地位置、各階段工期、機具功率、每日使用時段和進場限制。'),
    ('Construction', 'How can temporary power move with the work crew?',
     'Map each work zone to the construction schedule and note when tools run together. Site access, equipment moves and hydrogen deliveries determine whether a phased rental fits the job.',
     'Site location, dates for each phase, tool ratings, daily hours and access restrictions.'),
    ('建設工事', '工程に合わせて作業場所が変わるとき、仮設電源をどう手配する？',
     '工区ごとに電源が必要な期間と機材を同時に使う時間帯を整理します。搬入経路、機器の移設、水素の補給条件を踏まえ、工程に合わせたレンタルを検討します。',
     '現場の所在地、工程別の工期、機材の消費電力、使用時間帯、搬入制限。'))
scenario('emergency', ('charging','generator'),
    ('緊急備援與救災', '現場沒有固定電源，通訊器材如何輪流充電？',
     '依通訊器材的使用班次安排電池輪充，核對各類充電器的介面和同時充電需求。若還需供應照明等交流負載，另行評估發電機與補給條件。',
     '部署地點、電池規格、充電介面、同時充電數量與預計使用時間。'),
    ('Emergency response', 'How can crews recharge radios away from mains power?',
     'Plan battery rotation around crew shifts. Check connector types and how many devices must charge at once. For AC loads such as lighting, assess generator capacity and fuel access separately.',
     'Deployment location, battery specifications, connectors, simultaneous charging needs and operating hours.'),
    ('非常用電源・災害対応', '常設電源のない現場で通信機器をどう交代で充電する？',
     '交代勤務に合わせて電池の充電順序を決め、充電端子と同時充電台数を確認します。照明などの交流負荷がある場合は、発電機の容量と燃料の補給条件も別途検討します。',
     '設置場所、電池仕様、充電端子、同時充電台数、使用予定時間。'))
scenario('uav', ('uav-power','motor'),
    ('無人機產業', '巡檢酬載增加，還能飛完原定航線嗎？',
     '把航線分成起飛、懸停、巡航與返航，逐段比較用電需求。將酬載、動力模組和儲氫系統的重量一起納入，評估馬達匹配與返航所需的預留電量。',
     '機型、起飛重量、任務酬載、各飛行階段的時間及可用安裝空間。'),
    ('Industrial UAVs', 'Can a drone complete its inspection route with a heavier payload?',
     'Compare power demand during takeoff, hover, cruise and return. Account for the payload, power unit and hydrogen storage when assessing motor selection and the energy reserve for the return flight.',
     'Aircraft type, takeoff weight, payload, time in each flight phase and available mounting space.'),
    ('ドローン産業', '点検機器が重くなっても予定のルートを飛べる？',
     '離陸、ホバリング、巡航、帰還の各段階で必要な電力を比較します。搭載機器、動力モジュール、水素貯蔵システムの重量を含めて、モーターの適合性と帰還時に必要な予備電力量を検討します。',
     '機種、離陸重量、搭載重量、各飛行段階の時間、搭載スペース。'))
scenario('telecom', ('generator',),
    ('通訊與偏遠設施', '偏遠基地台兩次補給之間需要多少備援電力？',
     '將通訊設備的常態用電與散熱負載分開計算，再比對既有電池能支撐的時間、站點交通和補給間隔，估算發電機需接手的時段與用氫量。',
     '站點位置、日夜負載、現有電池容量、備援時數與可補給頻率。'),
    ('Remote telecom sites', 'How much backup power does a remote site need between deliveries?',
     'Separate the radio load from cooling demand. Compare existing battery runtime with site access and delivery intervals to estimate generator hours and hydrogen use.',
     'Site location, day and night loads, installed battery capacity, backup duration and delivery frequency.'),
    ('通信・遠隔施設', '山間部の基地局で、次の補給までに必要な予備電力は？',
     '通信機器と冷却設備の負荷を分けて集計します。既設電池の稼働可能時間と現地へのアクセス、補給間隔から、発電機の運転時間と水素消費量を見積もります。',
     '所在地、昼夜の負荷、既設電池の容量、必要なバックアップ時間、補給頻度。'))
scenario('events', ('rental',),
    ('戶外活動', '從搭台到撤場，哪個時段的用電量最高？',
     '分別列出搭台、彩排、正式活動和撤場的用電設備。比對音響、燈光與攤位的尖峰時段，再依場地方的進場規定安排租期和設備配置。',
     '場地平面圖、活動流程、各區用電清單及進撤場時間。'),
    ('Outdoor events', 'When does power demand peak between setup and teardown?',
     'List the equipment used during setup, rehearsal, the event and teardown. Check when sound, lighting and vendor loads overlap, then match equipment and rental dates to venue access.',
     'Site plan, event schedule, equipment loads by zone, and load-in and load-out times.'),
    ('屋外イベント', '設営から撤収まで、電力需要のピークはいつ？',
     '設営、リハーサル、本番、撤収の各段階で使う機材を整理します。音響、照明、出店ブースの使用時間が重なる時間帯を把握し、搬入出条件に合わせて機器構成とレンタル期間を検討します。',
     '会場図、進行表、エリア別の使用機材と消費電力、搬入出の時間。'))
scenario('off-grid', ('microgrid',),
    ('離網能源', '白天的太陽能發電如何銜接夜間用電？',
     '對照逐時用電與太陽能發電紀錄，找出夜間和低日照時段的電力缺口。再依可用儲能容量和供氫條件，評估電池放電與氫能發電的時段。',
     '逐時用電紀錄、既有發電與儲能容量、預計自主供電時間和補給條件。'),
    ('Off-grid facilities', 'How can a solar-powered site meet demand after sunset?',
     'Compare hourly demand with solar generation to find gaps overnight and on cloudy days. Use available battery capacity and hydrogen supply to plan when batteries discharge and fuel cells run.',
     'Hourly usage, installed generation and storage capacity, required autonomy and fuel access.'),
    ('オフグリッド', '太陽光発電のない夜間の電力をどう確保する？',
     '時間ごとの電力需要と太陽光の発電実績を照合し、夜間や日照の少ない時間帯の不足分を把握します。蓄電池の使用可能容量と水素の補給条件から、放電と水素発電の時間帯を検討します。',
     '時間別の電力使用量、既設の発電・蓄電容量、自立運転の希望時間、補給条件。'))

row('manufacturing','製造與技術實力','Manufacturing & engineering','製造と技術')
row('experience','母公司上元先進在台南累積十六年 CNC 精密加工、鈑金焊接、真空零組件與設備製造經驗。崇瀚動能以此為基礎，在台灣研發與整合氫燃料電池、電力控制及動力系統。','Our parent company, HiPrime Advanced, brings 16 years of CNC machining, sheet metal fabrication, welding, vacuum component and equipment manufacturing experience in Tainan. CHONEX builds on that foundation to develop and integrate fuel cells, power electronics and propulsion systems in Taiwan.','親会社の上元先進は台南で16年にわたり、CNC精密加工、板金・溶接、真空部品、設備製造に携わってきました。崇瀚動能はこの技術を基盤に、台湾で燃料電池、電力制御、動力システムの開発と統合に取り組んでいます。')
row('years','年精密製造經驗','years in precision manufacturing','年の精密製造経験')
row('news_h','最新消息與國際交流','News & international collaboration','ニュース・国際交流')
row('news_intro','從展會交流、技術來訪到氫能無人機試飛，回顧崇瀚動能的研發與合作紀錄。','Explore CHONEX flight tests, technical exchanges and trade show highlights.','飛行試験、技術交流、展示会での活動をご紹介します。')
row('expo',('2026-10','台灣國際智慧能源週回顧','回顧台北展會，了解氫能發電、移動供電及設備租賃在不同場域的應用。',None),('2026-10','Energy Taiwan in review','A look back at hydrogen generation, mobile power and equipment rental applications at the Taipei exhibition.',None),('2026-10','台湾国際スマートエネルギー展を振り返って','台北の展示会を振り返り、水素発電、移動電源、機器レンタルの用途をご紹介します。',None))
row('expo_alt','展會紀錄｜2026.10｜台北｜台灣國際智慧能源週會場','Event photo · Oct 2026 · Taipei · Energy Taiwan venue','展示会記録｜2026年10月｜台北｜台湾国際スマートエネルギー展会場')
row('purpose',['設備採購','設備租賃','客製化能源專案','OEM／ODM 合作','國際代理與通路合作','索取技術規格書','其他需求'],['Equipment purchase','Equipment rental','Custom energy project','OEM / ODM','International distribution','Request a data sheet','Other'],['設備購入','設備レンタル','個別エネルギー案件','OEM／ODM','海外代理店・販売提携','仕様書の請求','その他'])
PURPOSES = ['quote','rental','evaluation','oem','partner','datasheet','other']
row('ask','請提供使用地點、負載、使用期間或機型，方便工程團隊評估。','Tell us the site, load, operating period or aircraft model so our engineers can assess your request.','使用場所、負荷、利用期間、機種などをお知らせください。')
row('rental_cta','申請租賃報價','Request a rental quote','レンタル見積を依頼')
row('project_cta','洽詢專案評估','Request a project review','案件を相談する')
row('story_h','從精密製造的鋼鐵底蘊，燃起氫能未來的第一道火花。','From precision manufacturing to hydrogen power.','精密製造の現場から、水素エネルギーの未来へ。')
row('story',[
'崇瀚動能的故事，並非始於一個能源口號，而是源自台灣台南的工業製造現場。',
'在精密加工產業中，一個零件的尺寸、一處焊接接合、一個密封面的品質，都可能決定整套設備能否正常運轉。',
'母公司上元先進十六年來持續累積 CNC 精密加工、鈑金焊接、真空零組件及設備製造經驗，也讓我們更加理解工程設計與實際製造之間的距離。',
'當新能源技術逐漸走向工業應用，我們開始思考，是否能透過多年累積的製造能力，讓氫燃料電池不再只是單一能源技術，而是成為服務工業設備、移動載具及高空飛行平台的動力來源。',
'崇瀚動能因此展開能源與動力系統的發展。',
'從氫能發電機、微電網、移動式充電設備，到無人機馬達與氫燃料電池動力模組，我們持續探索精密製造與能源技術整合的可能性。',
'上元先進，專注精密製造。','崇瀚動能，專注能源與動力系統。'],[
'Our story began on a factory floor in Tainan, Taiwan.',
'A single dimension, weld or sealing surface can determine whether a whole machine works.',
'Over 16 years of CNC machining, sheet metal fabrication, welding, vacuum components and equipment manufacturing, our parent company, HiPrime Advanced, has learned what it takes to turn a drawing into working equipment.',
'As hydrogen technology moved into industrial use, we asked how that manufacturing experience could help bring fuel cell power to machinery, mobile equipment and aircraft.',
'That question led CHONEX into energy and propulsion systems.',
'Today we work on fuel cell generators, microgrids, HC-5000 mobile charging stations, UAV motors and hydrogen power units.',
'HiPrime Advanced focuses on precision manufacturing.','CHONEX focuses on energy and propulsion systems.'],[
'崇瀚動能の歩みは、台湾・台南の製造現場から始まりました。',
'一つの部品の寸法、溶接部の仕上げ、シール面の精度が、装置全体の動作を左右します。',
'親会社の上元先進は、16年にわたるCNC精密加工、板金・溶接、真空部品、設備製造を通じて、設計を実機に落とし込む経験を重ねてきました。',
'新しいエネルギー技術が産業に広がる中、その製造技術を生かし、燃料電池を産業設備、移動体、飛行体の動力にできないかと考えました。',
'ここから、崇瀚動能のエネルギー・動力システム開発が始まりました。',
'発電機、マイクログリッド、HC-5000 移動式水素充電ステーションからドローン用モーターや水素燃料電池モジュールまで、精密製造とエネルギー技術の融合に取り組んでいます。',
'上元先進は精密製造を担います。','崇瀚動能はエネルギー・動力システムを担います。'])
row('cooperation','國際交流與合作','International collaboration','国際交流と提携')
row('gen_intro','以 PEM 氫燃料電池為核心，透過氫氣與氧氣的電化學反應產生電力，使用端不直接排放二氧化碳。','PEM fuel cells generate electricity through an electrochemical reaction between hydrogen and oxygen, with no direct CO₂ emissions at the point of use.','固体高分子形燃料電池（PEM）は水素と酸素の電気化学反応で発電し、使用時に二酸化炭素を直接排出しません。')
row('gen_types',['可攜式氫燃料電池發電機','工業氫燃料電池發電機','大型工業氫燃料電池發電機'],['Portable fuel cell generator','Industrial fuel cell generator','Large industrial fuel cell generator'],['可搬型水素燃料電池発電機','産業用水素燃料電池発電機','大型産業用水素燃料電池発電機'])
row('gen_use',['戶外工作、無人機充電、小型工業設備、通訊設備與緊急備援。','適用於中型工業設備、營造工程、戶外活動及企業備援。依負載與氫氣供應條件選型。','面向大型工程、工業設施、企業能源備援及微電網整合，依場地、配電與能源管理需求評估。'],['For field work, UAV charging, small industrial loads, telecom equipment and backup power.','For mid-sized equipment, construction, outdoor events and business backup. Selection depends on load and hydrogen availability.','For major projects, industrial facilities, backup power and microgrids. Site conditions, distribution and energy management guide the design.'],['屋外作業、ドローン充電、小型産業設備、通信設備、非常用電源向け。','中規模設備、工事現場、屋外イベント、企業の予備電源向け。負荷と水素供給条件から選定します。','大型工事、産業施設、非常用電源、マイクログリッド向け。現場条件、配電、エネルギー管理に応じて検討します。'])
row('method','發電方式','Technology','発電方式')
row('pem','PEM 氫燃料電池','PEM hydrogen fuel cell','固体高分子形燃料電池（PEM）')
row('limit','110 V 與 220 V 同時使用時，合計負載仍須遵守設備總功率限制。','When using both voltages, keep the combined load within the unit’s total output limit.','110 Vと220 Vを同時に使用する場合も、合計負荷は装置の総出力上限内としてください。')
row('gen_pending','H-20、H-80 為型號。額定功率、尺寸、重量、耗氫量及電氣規格依專案確認。','H-20 and H-80 are model names. Confirm power ratings, dimensions, weight, hydrogen consumption and electrical specifications for each project.','H-20、H-80は型式名です。定格出力、寸法、質量、水素消費量、電気仕様は案件ごとにご確認ください。')
row('grid_h','客製化氫能微電網','Custom hydrogen microgrid','個別設計の水素マイクログリッド')
row('grid_note','500 kW 是客製專案的規劃級距，實際容量依負載設計。此方案尚未列為標準量產設備或商轉實績。','500 kW is a reference capacity for custom design. It does not indicate a production model or a commissioned installation.','500 kWは個別設計の目安です。標準量産機や商用運転実績を示す数値ではありません。')
row('grid_use','適用評估場域包括工業園區、半導體廠、資料中心、企業備援及離網設施。請提供負載曲線、備援時數及氫源條件。','For industrial parks, semiconductor plants, data centers, enterprise backup and off-grid facilities. Share the load profile, required backup duration and hydrogen availability.','工業団地、半導体工場、データセンター、企業の予備電源、独立電源を対象に、負荷曲線、必要な運転時間、水素供給条件を確認します。')
row('parts_h','系統規劃','System scope','システム構成')
row('parts',['氫燃料電池發電模組','氫氣供應與儲存系統','電池儲能系統 BESS','電力轉換系統 PCS','能源管理系統 EMS','配電與保護系統','遠端監控與能源調度','模組化擴充規劃'],['Fuel cell generation','Hydrogen supply and storage','Battery storage (BESS)','Power conversion (PCS)','Energy management (EMS)','Distribution and protection','Remote monitoring and dispatch','Modular expansion'],['燃料電池発電モジュール','水素供給・貯蔵','蓄電システム（BESS）','電力変換（PCS）','エネルギー管理（EMS）','配電・保護','遠隔監視・需給制御','モジュール増設計画'])
row('rent_h',['短期租賃','長期租賃','專案型能源供應','設備測試與概念驗證','租賃商與通路合作'],['Short-term rental','Long-term rental','Project power supply','Testing & proof of concept','Rental and channel partners'],['短期レンタル','長期レンタル','案件別電力供給','機器試験・概念実証','レンタル・販売提携'])
row('rent',['適合展覽、戶外活動、工程臨時供電、設備測試及短期作業。','適合長期營造工程、企業設施、偏遠站點及備援用電。','依實際負載、使用期間、部署地點及氫氣供應條件規劃專案供電。','在採購前透過場域測試，評估設備整合的可行性。','與設備租賃商、工程公司、能源服務商及系統整合商共同開發市場。'],['Exhibitions, outdoor events, temporary site power and equipment tests.','Extended construction projects, business facilities, remote sites and backup loads.','Plan around power demand, duration, location and local hydrogen supply.','Use site trials to assess integration before buying equipment.','For rental firms, contractors, energy service companies and system integrators.'],['展示会、屋外イベント、工事用仮設電源、設備試験など。','長期工事、企業施設、遠隔拠点、予備電源向け。','負荷、期間、設置場所、水素供給条件に合わせて計画します。','購入前の現場試験で設備との適合性を評価します。','レンタル会社、施工会社、エネルギー事業者、システムインテグレーターとの協業。'])
row('process','租賃流程','Rental process','レンタルの流れ')
row('steps',['需求確認','負載評估','設備選型','氫氣供應規劃','報價與合約','設備部署','租期服務','設備回收'],['Define needs','Assess load','Select equipment','Plan fuel supply','Quote & contract','Deploy','Provide support','Collect equipment'],['要件確認','負荷評価','機種選定','水素供給計画','見積・契約','設置','期間中の支援','回収'])
row('rent_quote','租賃報價依設備、租期、氫氣用量、運輸、部署及技術服務條件確認。','Quotes depend on equipment, duration, hydrogen use, transport, deployment and technical support.','機器、期間、水素使用量、輸送、設置、技術支援の条件によりお見積もりします。')
row('charge_intro','HC-5000 結合氫燃料電池發電、電力轉換、充電控制及移動部署設計，為遠離固定電網的設備提供電力。','The HC-5000 mobile fuel cell system converts hydrogen into electricity and controls charging for equipment away from grid connections.','HC-5000 は水素燃料電池発電、電力変換、充電制御を移動型設備に統合し、電力網から離れた機器に給電します。')
row('charges',['無人機野外作業基地與地面充電','農業與工業巡檢','偏遠工程及戶外設備','緊急救援與通訊支援','客製化移動載具充電'],['UAV field bases and ground charging','Agricultural and industrial inspection','Remote work sites and outdoor equipment','Emergency and communications support','Custom charging for mobile platforms'],['ドローンの屋外拠点と地上充電','農業・産業点検','遠隔工事現場・屋外機器','災害救援・通信支援','移動体向けの個別充電設計'])
row('flow',['氫氣供應系統','氫燃料電池發電系統','電力轉換與能源管理','儲能緩衝系統（依配置）','充電管理與輸出介面','無人機及其他移動設備'],['Hydrogen supply','Fuel cell generation','Power conversion and energy management','Battery buffer, if specified','Charging control and output interface','UAVs and mobile equipment'],['水素供給','水素燃料電池発電','電力変換・エネルギー管理','蓄電バッファー（構成による）','充電制御・出力端子','ドローン・移動機器'])
row('charge_note','充電輸出功率、燃料電池額定功率及儲能配置分別評估。詢價時請提供電池規格、充電介面及同時充電的設備數量。','Charging output, rated fuel cell power and battery storage are assessed separately. Send battery specifications, connector type and the number of devices to charge at once.','充電出力、燃料電池の定格出力、蓄電構成は個別に評価します。電池仕様、端子、同時充電台数をお知らせください。')
MOTORS = ['2810','2812','3115','4006','5008']
row('motor_intro','以精密加工、動力匹配、重量控制及散熱需求為基礎，發展無人機無刷馬達系列。','We evaluate machining tolerances, propulsion matching, weight and thermal requirements when selecting a UAV motor.','精密加工、動力の適合性、軽量化、放熱を考慮し、ドローン用ブラシレスモーターを開発します。')
row('motor_use',['輕量型動力','均衡型動力','工業多軸動力','大尺寸螺旋槳動力','大型多軸動力'],['Lightweight platforms','Balanced performance','Industrial multirotors','Large propellers','Large multirotors'],['軽量機向け','バランス重視','産業用マルチコプター向け','大型プロペラ向け','大型マルチコプター向け'])
row('selection','初步選型方向','Preliminary selection guide','機種選定の目安')
row('fields',['KV 值','重量','工作電壓','電流','推力','效率','安裝尺寸','螺旋槳配置','性能測試曲線'],['KV rating','Weight','Voltage','Current','Thrust','Efficiency','Mounting dimensions','Propeller','Performance curves'],['KV値','質量','動作電圧','電流','推力','効率','取付寸法','プロペラ構成','性能試験曲線'])
row('motor_request','請提供機型、起飛重量、電池電壓與螺旋槳尺寸，我們將依條件核對選型與測試資料。','Share the platform, takeoff weight, battery voltage and propeller dimensions for a review of motor fit and available test data.','機種、離陸重量、電池電圧、プロペラ寸法をお知らせください。選定条件と試験資料を確認します。')
row('hybrid','氫電混合動力架構','Hybrid power architecture','水素ハイブリッド動力構成')
row('hybrid_p','氫燃料電池動力模組（HPU）提供持續電力，緩衝電池因應起飛、爬升等短時負載變化。電力管理系統依飛行階段分配電力，供應無刷馬達及機載設備。','The hydrogen power unit (HPU) supplies continuous power. A buffer battery handles changing loads during takeoff and climb. Power management allocates energy to the motors and onboard equipment throughout the flight.','水素燃料電池モジュール（HPU）が継続的に給電し、離陸・上昇時の負荷変動を蓄電池が補います。電力管理システムが飛行段階に応じてモーターと搭載機器に電力を分配します。')
row('platforms',['X8 共軸八軸無人機','VTOL 垂直起降定翼無人機','氫燃料電池內部結構','氫能動力測試平台','機艙空間與整合','地面監控與遙測','場域維護與檢查'],['X8 coaxial octocopter','VTOL fixed-wing aircraft','Fuel cell system layout','Hydrogen power test bench','Airframe integration','Ground monitoring','Field access and inspection'],['X8 同軸8ローター機','垂直離着陸固定翼機（VTOL）','燃料電池システムの内部構成','水素動力試験ベンチ','機体への搭載','地上監視・テレメトリー','現場での点検性'])
row('platform_p',['四臂上下配置八組動力，評估懸停功率、任務載重及供電時間。','垂直起降與定翼巡航的負載不同，需分段評估。圖為定翼平台概念，未展示垂直升力機構。','從機身剖面了解電堆、供氫與散熱模組的相對位置。','在地面比對穩態負載、瞬時需求與散熱條件。','評估儲氫、電堆與緩衝電池占用的空間和重量分布。','規劃飛行資料、供電狀態與任務紀錄的整合。','在配置階段保留檢查空間，配合地勤作業。'],['Four arms carry eight coaxial drives. Review hover demand, payload and duty time together.','Vertical lift and cruise have different power profiles. The fixed-wing concept shown does not depict lift hardware.','See the relative positions of the stack, hydrogen supply and cooling modules.','Compare sustained demand, short load changes and cooling conditions on the ground.','Review space and weight distribution for hydrogen storage, stack and battery.','Plan how to monitor power and record mission data.','Allow room for ground crews to inspect equipment.'],['4本のアームに上下8組の動力を配置。ホバリング電力、搭載量、運転時間を検討します。','離着陸と巡航で異なる負荷を評価します。図は固定翼機の概念図で、垂直揚力機構は示していません。','スタック、水素供給、冷却系の位置関係を断面図で示します。','定常負荷、短時間の負荷変動、放熱条件を地上で比較します。','水素貯蔵、スタック、蓄電池の搭載空間と重量配分を確認します。','飛行情報、電源状態、運用記録の連携を検討します。','地上作業に必要な点検スペースを考慮します。'])
row('fixedwing_flight_title','定翼巡航平台概念','Fixed-wing cruise concept','固定翼巡航機のイメージ')
row('fixedwing_flight_detail','圖為定翼飛行平台示意，非實機試飛或續航驗證紀錄。','This image illustrates a fixed-wing flight platform, not evidence of an actual test flight or validated endurance.','固定翼飛行プラットフォームのイメージであり、実機の試験飛行や航続時間の検証記録ではありません。')
row('custom','客製化動力系統整合','Custom propulsion integration','動力システムの個別設計')
row('custom_p','請提供機型、可用空間、起飛重量、任務酬載及目標飛行時間。圖像說明整合概念，實際續航依機體、氫氣存量與任務條件評估。','Send the aircraft type, space envelope, takeoff weight, payload and target duration. Illustrations show concepts. Endurance depends on the airframe, available hydrogen and mission.','機種、搭載スペース、離陸重量、搭載量、目標飛行時間をお知らせください。図は構成例です。航続時間は機体、水素搭載量、飛行条件により異なります。')
row('seo','氫燃料電池發電機、微電網與無人機動力','Hydrogen Power Systems & UAV Propulsion','水素燃料電池発電機・マイクログリッド・ドローン動力')
row('event_short','活動回顧','Event recap','開催報告')
for lang,t in T.items():
    t['nav'] = list(zip(t['navtext'], ['about','#products','applications','news']))
    t['products'] = {key:dict(name=t['names'][i],short=t['shorts'][i],alt=t['alt'][i],tagline=t['taglines'][i]) for i,key in enumerate(PRODUCTS)}
    t['events'].insert(0,t['expo'])
    t['pages']['contact']['purposes']=dict(zip(PURPOSES,t['purpose']))
    t['pages']['contact']['desc']=t['ask']+' '+(', ' if lang=='en' else '、').join(t['purpose'][:5])
    def meta(key,name,summary):
        title = name + (' | CHONEX' if lang=='en' else '｜崇瀚動能 CHONEX')
        t['pages'].setdefault(key,{}).update(title=title,desc=summary)
    meta('home',t['seo'],t['intro'])
    meta('about',t['navtext'][0],t['experience'])
    meta('applications',t['apps_h'],t['apps_intro'])
    meta('news',t['news_h'],t['news_intro'])
    for key,d in t['products'].items():
        meta(key,d['name'],d['short'])
    t['pages']['generator']['desc']='H-3 · '+GENERATOR_CONTINUOUS+' / '+GENERATOR_MAXIMUM+' · '+t['ac_short']+' H-20 / H-80'



# 2026-12-17: user-supplied Traditional Chinese About copy and exact photograph mapping.
ABOUT_ZH = {'title': '關於我們｜崇瀚動能科技 CHONEX POWER',
 'meta_desc': '關於崇瀚動能科技 CHONEX POWER：從十六年精密製造底蘊，走向氫能無人機、可攜式發電與移動式能源補給系統整合。',
 'hero': {'heading': '以十六年微米級工藝為骨，',
          'accent': '以潔淨氫能為翼',
          'intro': '從台灣第一台多軸氫能無人機，到全場景移動式氫能供電系統——崇瀚動能，持續定義高效氫能動力的演進極限。'},
 'story': {'title': '品牌故事：從半導體精密製造，走向氫能系統整合',
           'paragraphs': ['在台南的精密製造聚落裡，我們花了超過十六年的時間，與千分之一公釐（微米）的誤差搏鬥。',
                          '團隊自「世構科技（現為上元先進股份有限公司）」起步，長期深耕半導體設備與高科技關鍵零組件的 CNC '
                          '精密加工。在無數個機台日夜運轉的歷程中，我們深刻體會：真正的系統可靠度，藏在肉眼看不見的公差控制、高氣密流道與極致結構強度裡。',
                          '當全球淨零碳排與無人載具的浪潮迎面而來，我們看見了傳統電池在「高負載」與「長續航」之間的物理瓶頸，也看見了離網場域對低噪音、零排放備援電力的迫切需求。我們不禁思考：「如果將我們最擅長的輕量化結構加工、精密供氫管路整合，結合使用時不直接排放 CO₂ 的氫燃料電池，能為產業帶來什麼樣的改變？」',
                          '於是，崇瀚動能科技（CHONEX POWER）應運而生。這不是憑空想像的跨界，而是十六年硬核製造底蘊與前瞻能源技術的深度匯流。']},
 'milestones': {'title': '研發演進里程碑：見證每一次的動力躍升',
                'intro': '我們不滿足於實驗室裡的數據，而是透過快速的世代迭代，將氫能動力一步步推向真實的工業與商用現場：',
                'first': {'title': '第一代破局｜奠定台灣氫能飛行與發電基石',
                          'model': '第一代 4kW 多軸氫能無人機 ＆ 3kW 氫能發電機',
                          'story': '我們從零開始突破重量與散熱的雙重極限，成功整合空冷式燃料電池電堆與輕量化機身，打造出台灣第一台多軸氫能無人機（4kW）與首代 3kW '
                                   '氫能發電機。這項突破不僅登上《工商時報》等媒體版面，更向市場證明了台灣本土團隊具備從關鍵零件加工到氫能整機系統整合的自主研發實力。'},
                'second': {'title': '第二代進化｜功率全面升級，邁向重載與高可靠度實戰',
                           'model': 'CHONEX FC-6000 第二代 6kW 八軸重載氫能無人機 ＆ H2-5000 5kW 可攜式氫能發電機',
                           'story': '經過一年的實測數據累積與結構優化，我們迎來了全面進化的第二代產品線：',
                           'features': [{'title': '空中重載新標竿（CHONEX FC-6000）：',
                                         'body': '動力系統躍升至 6kW '
                                                 '級距，採用同軸八旋翼（X8）重載架構與雙碳纖維儲氫瓶配置，結合精密不鏽鋼供氫管路，讓高負載巡檢、物資投送與長航時任務不再受限於電量焦慮。'},
                                        {'title': '地面潔淨電力核心（H2-5000）：',
                                         'body': '輸出功率提升至 '
                                                 '5kW，在維持極致緊湊體積的同時，強化了散熱風道、工業級防護外殼與智能數位監控介面，成為離網施工、緊急救災與大型戶外活動低噪音、零排放的可靠電力心臟。'}]},
                'charging': {'title': '2026 年 11 月｜打通能源補給最後一哩路',
                             'model': '首台移動式氫能充電樁 HC-5000（5kW 級距）',
                             'story': '2026 年 11 '
                                      '月，崇瀚動能正式發表第一台移動式氫能充電樁 HC-5000，由母公司上元先進精密製造支持、崇瀚動能完成系統整合，將產品版圖從「空中載具」與「獨立發電」延伸至「移動式能源補給基礎設施」。結合可視化雙儲氫瓶監測、大螢幕智慧控管與標準化充電槍介面，無需依賴繁瑣的固定式電網擴容，即可為電動載具、無人機隊與臨時場域提供隨推隨充的潔淨電力。'}},
 'images': [{'filename': '工商時報_第一代4kW無人機與3kW發電機合照.jpg',
             'alt': '工商時報報導紀錄中的第一代 4kW 多軸氫能無人機與 3kW 氫能發電機合照',
             'caption': '圖／工商時報報導紀錄：台灣首台 4kW 多軸氫能無人機與 3kW 氫能發電機',
             'label': '第一代氫能飛行與發電',
             'index': '01'},
            {'filename': 'CHONEX_FC-6000_八軸無人機正面.jpeg',
             'alt': 'CHONEX FC-6000 第二代 6kW 八軸重載氫能無人機正面',
             'caption': 'CHONEX FC-6000 第二代 6kW 八軸重載氫能無人機',
             'label': '空中 / CHONEX FC-6000',
             'index': '02'},
            {'filename': 'H2-5000_5kW發電機.jpeg',
             'alt': 'H2-5000 5kW 可攜式氫能發電機',
             'caption': 'H2-5000 5kW 可攜式氫能發電機',
             'label': '地面 / H2-5000',
             'index': '03'},
            {'filename': '5kW移動式氫能充電樁.jpeg',
             'alt': '崇瀚動能首台移動式氫能充電樁 HC-5000，5kW 級距',
             'caption': '崇瀚動能首台移動式氫能充電樁 HC-5000（5kW 級距）',
             'label': 'HC-5000 移動式氫能充電樁',
             'index': '04'}],
 'values': {'title': '我們的核心價值',
            'items': [{'title': '半導體級工藝底蘊：',
                       'body': '從一顆精密閥件到整機結構，承襲母體團隊 16 年精密製造與高氣密品管標準，將工業級可靠度注入每一套氫能系統。'},
                      {'title': '快速迭代的工程實力：', 'body': '從 4kW 到 6kW、從發電機到 HC-5000 移動式充電樁，我們以實戰需求驅動每一次技術升級，拒絕停留在紙上談兵。'},
                      {'title': '全場景氫能生態系：', 'body': '串聯「發電、儲能、補能、飛行」，為企業、工業場域與政府單位提供真正可落地的氫能解決方案。'}]},
 'contact': {'title': '準備好迎接無續航焦慮的潔淨動力了嗎？',
             'body': '無論是重載氫能無人機專案合作、企業低碳備援電力規劃，或客製化氫能系統整合，歡迎隨時與崇瀚動能工程團隊聯繫，一同開啟氫能動力的新篇章。',
             'cta': '聯繫工程團隊 / 洽詢合作'}}
T["zh"]["pages"]["about"].update(title=ABOUT_ZH["title"], desc=ABOUT_ZH["meta_desc"])

# 2026-12-18: en/ja About milestones, translated from ABOUT_ZH['milestones'] at the owner's request.
# The owner decided en/ja must not claim "Taiwan's first"; zero-carbon wording follows the approved
# "no direct CO2 emissions at the point of use". Product names follow the approved NEWS_CONTENT terms.
# Photos reuse ABOUT_ZH['images'] filenames; missing files show the news-style placeholder text.
ABOUT_MILESTONES = {
 'en': {'eyebrow': 'ENGINEERING EVOLUTION',
        'title': 'Engineering milestones',
        'intro': 'We take hydrogen power beyond lab data through fast generational iteration, moving it step by step into real industrial and commercial use.',
        'model_label': 'Representative models: ',
        'story_label': 'Milestone: ',
        'placeholder': 'Image placeholder',
        'read': 'Read the Commercial Times article (in Chinese)',
        'first': {'label': 'GENERATION 01 / FOUNDATIONS',
                  'title': 'Generation 1: Building the foundation for hydrogen flight and power',
                  'model': 'First-generation 4kW hydrogen multirotor and 3kW hydrogen fuel cell generator',
                  'story': 'Starting from scratch, we worked through the twin limits of weight and heat, integrating an air-cooled fuel cell stack with a lightweight airframe to build our first-generation 4kW hydrogen multirotor and 3kW hydrogen fuel cell generator. The work was featured in the Commercial Times and other media, and showed that our Taiwan-based team can take a hydrogen system from machining its key parts to integrating the complete unit.'},
        'second': {'label': 'GENERATION 02 / UPGRADE',
                   'title': 'Generation 2: More power for heavy-lift, high-reliability work',
                   'model': 'FC-6000, a 6kW hydrogen-powered heavy-lift octocopter, and H2-5000, a 5kW portable hydrogen fuel cell generator',
                   'story': 'After a year of field data and structural refinement, we introduced a fully upgraded second-generation product line:',
                   'features': [{'title': 'In the air: CHONEX FC-6000. ',
                                 'body': 'Power rises to the 6kW class. A coaxial eight-rotor (X8) heavy-lift layout carries two carbon-fiber hydrogen cylinders fed through precision stainless steel hydrogen lines, so heavy inspection, payload delivery and long-endurance missions are less constrained by battery capacity.'},
                                {'title': 'On the ground: H2-5000. ',
                                 'body': 'Output rises to 5kW in a compact body, with improved cooling airflow, an industrial-grade protective enclosure and a digital monitoring interface. It supplies low-noise power with no direct CO₂ emissions at the point of use for off-grid construction, emergency response and large outdoor events.'}]},
        'charging': {'label': '2026.11 / MOBILE ENERGY SUPPLY',
                     'title': 'November 2026: Closing the last mile of energy supply',
                     'model': 'HC-5000, our first mobile hydrogen charging station (5kW class)',
                     'story': 'In November 2026, CHONEX launched the HC-5000, its first mobile hydrogen charging station. Supported by precision manufacturing at parent company HiPrime Advanced and integrated by CHONEX, it extends our range from aerial vehicles and standalone generation to mobile energy-supply infrastructure. Visible pressure monitoring for dual hydrogen cylinders, a large smart-control display and a standard charging connector let it charge electric vehicles, drone fleets and temporary sites on demand, without waiting for fixed grid upgrades.'},
        'images': [{'alt': 'First-generation 4kW hydrogen UAV and 3kW hydrogen fuel cell generator',
                    'caption': 'From Commercial Times coverage: first-generation 4kW hydrogen multirotor and 3kW hydrogen fuel cell generator',
                    'label': 'Generation 1: hydrogen flight and power'},
                   {'alt': 'Front view of the CHONEX FC-6000 6kW heavy-lift hydrogen octocopter',
                    'caption': 'CHONEX FC-6000 second-generation 6kW heavy-lift hydrogen octocopter',
                    'label': 'In the air / CHONEX FC-6000'},
                   {'alt': 'H2-5000 5kW portable hydrogen fuel cell generator',
                    'caption': 'H2-5000 5kW portable hydrogen fuel cell generator',
                    'label': 'On the ground / H2-5000'},
                   {'alt': 'HC-5000 5kW mobile hydrogen charging station',
                    'caption': "HC-5000, CHONEX's first mobile hydrogen charging station (5kW class)",
                    'label': 'HC-5000 mobile hydrogen charging station'}]},
 'ja': {'eyebrow': 'ENGINEERING EVOLUTION',
        'title': '研究開発のマイルストーン',
        'intro': '実験室のデータにとどまらず、世代ごとの迅速な改良を重ね、水素動力を実際の産業・商用の現場へ一歩ずつ広げてきました。',
        'model_label': '代表機種：',
        'story_label': 'マイルストーン：',
        'placeholder': '画像予定位置',
        'read': '工商時報の記事を読む',
        'first': {'label': 'GENERATION 01 / 第1世代',
                  'title': '第1世代｜水素による飛行と発電の基盤づくり',
                  'model': '第1世代4kW水素マルチロータードローン、3kW水素燃料電池発電機',
                  'story': '重量と放熱という二つの課題にゼロから取り組み、空冷式燃料電池スタックと軽量機体を統合して、第1世代の4kW水素マルチロータードローンと3kW水素燃料電池発電機を開発しました。この成果は工商時報などのメディアで紹介され、主要部品の加工から水素システム全体の統合まで、台湾のチームが自社で開発できることを示しました。'},
        'second': {'label': 'GENERATION 02 / 第2世代',
                   'title': '第2世代｜出力を高め、重量物運搬と高信頼性の実運用へ',
                   'model': 'CHONEX FC-6000（6kW・重量物対応の水素8ロータードローン）、H2-5000（5kW可搬型水素燃料電池発電機）',
                   'story': '1年間の実測データの蓄積と構造の最適化を経て、全面的に進化した第2世代製品ラインを開発しました。',
                   'features': [{'title': '空：CHONEX FC-6000　',
                                 'body': '動力システムを6kW級に高め、同軸8ローター（X8）の重量物対応構成に炭素繊維製の水素容器2本を搭載。精密なステンレス製水素供給配管と組み合わせ、高負荷の点検、物資輸送、長時間飛行の任務でバッテリー容量の制約を受けにくくしました。'},
                                {'title': '地上：H2-5000　',
                                 'body': '出力を5kWに高めつつコンパクトな筐体を維持し、冷却風路、産業用保護筐体、デジタル監視インターフェースを強化しました。使用時にCO₂を直接排出しない低騒音の電源として、オフグリッドの工事現場、緊急災害対応、大型屋外イベントに対応します。'}]},
        'charging': {'label': '2026.11 / 移動式エネルギー補給',
                     'title': '2026年11月｜エネルギー補給のラストワンマイルをつなぐ',
                     'model': '崇瀚動能初の移動式水素充電ステーション HC-5000（5kW級）',
                     'story': '2026年11月、崇瀚動能は初の移動式水素充電ステーション「HC-5000」を発表しました。親会社である上元先進の精密製造と崇瀚動能のシステム統合により、製品領域を「飛行体」と「単独発電」から「移動式エネルギー補給インフラ」へ広げています。水素容器2本の圧力可視化、大型スマート制御画面、標準化された充電コネクターを備え、固定式の電力網増強を待たずに、電動車両、ドローン群、仮設現場へ必要な場所で充電を提供します。'},
        'images': [{'alt': '第1世代4kW水素ドローンと3kW水素燃料電池発電機',
                    'caption': '工商時報の報道より：第1世代4kW水素マルチロータードローンと3kW水素燃料電池発電機',
                    'label': '第1世代：水素による飛行と発電'},
                   {'alt': 'CHONEX FC-6000 6kW重量物対応水素8ロータードローンの正面',
                    'caption': 'CHONEX FC-6000 第2世代 6kW重量物対応水素8ロータードローン',
                    'label': '空 / CHONEX FC-6000'},
                   {'alt': 'H2-5000 5kW可搬型水素燃料電池発電機',
                    'caption': 'H2-5000 5kW可搬型水素燃料電池発電機',
                    'label': '地上 / H2-5000'},
                   {'alt': 'HC-5000 5kW移動式水素充電ステーション',
                    'caption': '崇瀚動能初の移動式水素充電ステーション HC-5000（5kW級）',
                    'label': 'HC-5000 移動式水素充電ステーション'}]}}


# 2026-12-17: complete suite copy confirmed by the user for public release.
SYNC_CONTENT = {'zh': {'productsTitle': '我們不跟電網比一度電多少錢，我們解決的是「沒電可用的那一刻」',
        'productsIntro': '從高空重載飛行、隨推隨用的現場補能，到 AI 資料中心與重型工地所需的 MW 級不斷電核心——全面涵蓋 PEMFC 與 SOFC '
                         '雙燃料電池技術路線，當時間、安全與零排放成為首要考量，氫能是值得優先評估的方案。',
        'systemsTitle': '四大核心動力系統｜從空中任務到 MW 級工業主力供電',
        'modelLabel': '型號：',
        'introLabel': '簡介：',
        'highlightsLabel': '核心亮點：',
        'products': [{'id': 'fc-6000',
                      'title': '空中重載長航時引擎',
                      'model': 'CHONEX FC-6000（6kW 八軸重載氫能無人機）',
                      'filename': 'CHONEX_FC-6000_八軸無人機正面.jpeg',
                      'intro': '打破傳統鋰電池載重與續航難以兼得的物理瓶頸，將飛行時間大幅延伸，專為高單價工業巡檢、邊海防偵蒐、長距離物資投送與特殊任務打造。',
                      'highlights': ['6kW 級距空冷式燃料電池電堆整合，續航力較傳統鋰電大幅躍升',
                                     '同軸八旋翼（X8）重載穩定架構，應對嚴苛天候與高負載需求',
                                     '雙碳纖維儲氫瓶與精密不鏽鋼供氫管路，兼具輕量與高氣密安全']},
                     {'id': 'h2-5000',
                      'title': '隨推隨用的靜音電力心臟',
                      'model': 'H2-5000（5kW 可攜式氫能發電機）',
                      'filename': 'H2-5000_5kW發電機.jpeg',
                      'intro': '體積緊湊的 5kW 移動式發電系統，提供低噪音、零廢氣（僅排出水）的潔淨電力，適合有夜間噪音管制的場域。',
                      'highlights': ['5kW 穩定輸出，搭配工業級防護外殼，隨推即用',
                                     '低噪音運轉、無油煙異味，使用時不直接排放 CO₂',
                                     '內建智能數位監控介面，操作直覺且具備多重安全防護']},
                     {'id': 'mobile-5kw',
                      'title': '打破電網限制的能源站',
                      'model': 'HC-5000（5kW 移動式氫能充電樁）',
                      'filename': '5kW移動式氫能充電樁.jpeg',
                      'intro': '串聯發電、儲能與補能最後一哩路，無需申請繁瑣的固定式電網擴容，即可為電動載具、無人機隊與臨時場域提供隨推隨充的潔淨電力。',
                      'highlights': ['整合可視化雙儲氫瓶壓力監測，即時掌握剩餘能源狀態',
                                     '大螢幕智慧控管與標準化充電槍介面，操作簡單快速',
                                     '高度機動部署，靈活支援無電網工地、道路救援與戶外活動']},
                     {'id': 'h2-80k',
                      'title': '80kW～MW 級大型氫能發電機組（PEMFC / SOFC 雙路線）',
                      'model': 'H2-80K（80kW 重型工地與工業備援氫能發電機／可模組化擴充至 MW 級）',
                      'filename': 'H2-80K_80kW工地用氫能發電機.jpeg',
                      'intro': '採模組化、即插即用架構設計，支援 PEMFC（快速啟停、高機動備援）與 SOFC（固態氧化物燃料電池，高發電效率、適合長時穩定基載與多元燃料）雙技術路線，專為 AI '
                               '資料中心與半導體備援、大型重型工地、冷鏈倉儲與災區微電網打造，為重視低噪音、無黑煙的場域提供柴油發電機組以外的備援電力選項。',
                      'highlights': ['80kW 起跳、可併聯擴充至 MW 級，滿足重型負載與大型設施備援',
                                     '涵蓋 PEMFC 與 SOFC 雙技術配置，兼顧「即時應急啟停」與「高效率長時基載」',
                                     '即插即用的分散式電力島，無須等待冗長的電網擴容與臨時電申請']}],
        'technologyTitle': '從多元燃料轉化到全場景電力輸出',
        'technologyIntro': '崇瀚動能不拘泥於單一發電硬體，而是整合 PEMFC、SOFC、複合式雙軌架構與氨裂解製氫技術，針對不同場域的燃料條件與負載曲線，提供最具經濟效益的氫能動力配置。',
        'featuresLabel': '特色：',
        'usesLabel': '主力對應：',
        'technologies': [{'id': 'pemfc',
                          'code': 'PEMFC',
                          'title': 'PEMFC 質子交換膜燃料電池',
                          'tag': '快速啟停・高機動',
                          'features': '低溫快速啟動、體積緊湊、使用時僅排出水、不直接排放 CO₂，對負載劇烈變化反應極為靈敏。',
                          'uses': 'CHONEX FC-6000 氫能無人機、H2-5000 可攜式發電機、HC-5000 5kW 移動式氫能充電樁、災區與工地應急電源。'},
                         {'id': 'sofc',
                          'code': 'SOFC',
                          'title': 'SOFC 固態氧化物燃料電池',
                          'tag': '高效率基載・冷熱電三聯供',
                          'features': '發電效率高且燃料彈性大（適用氫氣、天然氣、生質氣／沼氣），可結合餘熱回收實現熱電共生（CHP）或驅動製冷（CCHP 冷熱電三聯供）。',
                          'uses': 'H2-80K～MW 級大型發電機組、醫院／飯店／食品廠熱電共生、AI 資料中心與大型冷鏈倉儲穩定基載。'},
                         {'id': 'hybrid',
                          'code': 'SOFC + PEMFC',
                          'title': 'SOFC ＋ PEMFC 複合式混合動力系統（Hybrid System）',
                          'tag': '基載穩定 ＋ 瞬間削峰填谷',
                          'features': '結合兩大技術互補優勢——由 SOFC 負責 24 小時高效率穩定基載輸出與餘熱回收，並由 PEMFC '
                                      '負責應對瞬間湧現的尖峰負載與應急快速啟動，大幅提升系統整體反應速度與設備壽命。',
                          'uses': '用電波動劇烈的 AI 算力中心、半導體廠區微電網、大型工業園區不斷電核心。'},
                         {'id': 'ammonia',
                          'code': 'NH₃ → H₂',
                          'title': '氨裂解產氫與多元燃料整合',
                          'tag': '突破氫氣高壓儲運瓶頸',
                          'features': '以容易在常溫微加壓下液化儲運的「氨（NH₃）」作為氫氣載體，透過現場氨裂解技術即產即用高純度氫氣，大幅降低長距離高壓氫氣鋼瓶運輸與儲存門檻；亦支援農畜牧沼氣／生質氣轉化發電。',
                          'uses': '港口與離島獨立微電網、大型加氫據點、工業園區集中供氫與長期固定式發電系統。'}],
        'applicationsButton': '查看 12 大實戰應用場景 ↓',
        'applicationsTitle': '哪些關鍵時刻，氫能無可取代？',
        'applicationsIntro': '參考全球氫能領先國家的實戰邏輯——沒有人拿氫能去跟便宜的民生電網硬碰硬。當「停電損失遠高於電費」、「等待電網拉線太久」、「噪音廢氣無法合規」，或「人員來回換電池成本太高」時，以下是氫能真正無可取代的 '
                             '12 大關鍵場域：',
        'applicationsWallTitle': '12 大應用情境卡片牆',
        'applications': [{'id': 'disaster',
                          'title': '災難救援與社區微電網',
                          'subtitle': '斷路斷電時，80kW 進駐即點亮災區與生命線',
                          'filename': '災難救援與社區微電網.jpg'},
                         {'id': 'data-centers',
                          'title': 'AI 資料中心與半導體備援',
                          'subtitle': 'SOFC＋PEMFC 雙軌配置，免等電網升級的 MW 級不斷電保險',
                          'filename': 'AI資料中心與半導體備援.jpg'},
                         {'id': 'communications',
                          'title': '關鍵通訊與高抗災據點',
                          'subtitle': '颱風斷網也不怕的長時待機備援防線',
                          'filename': '關鍵通訊與高抗災據點.jpg'},
                         {'id': 'events',
                          'title': '影視展演與大型活動',
                          'subtitle': '零廢氣、低噪音，不擾民的潔淨電力',
                          'filename': '影視展演與室內密閉空間.jpg'},
                         {'id': 'inspection',
                          'title': '高單價工業與能源巡檢',
                          'subtitle': '告別 20 分鐘換電，大幅延伸長航時任務效率',
                          'filename': '高單價工業與能源巡檢.jpg'},
                         {'id': 'construction',
                          'title': '企業 ESG 與重型綠色工地',
                          'subtitle': '80kW 扛下主力負載，HC-5000 5kW 充電樁隨推隨充',
                          'filename': '企業ESG與重型綠色工地.jpg'},
                         {'id': 'agriculture',
                          'title': '農漁牧業高價值備援',
                          'subtitle': '守住魚塭水車與溫室環控的最後防線',
                          'filename': '農漁牧業高價值備援.jpg'},
                         {'id': 'cold-chain',
                          'title': '冷鏈倉儲與行動餐車市集',
                          'subtitle': '零油煙味不斷電，守住生鮮品質與品牌質感',
                          'filename': '冷鏈倉儲與行動餐車市集.jpg'},
                         {'id': 'defense',
                          'title': '國防、海巡與邊防靜音偵蒐',
                          'subtitle': '低噪音、低熱源的長航時戰術優勢',
                          'filename': '國防海巡與邊防靜音偵蒐.jpg'},
                         {'id': 'ecotourism',
                          'title': '頂級露營與生態旅遊',
                          'subtitle': '落實無痕山林，不擾亂秘境的安靜電力',
                          'filename': '頂級露營與生態旅遊.jpg'},
                         {'id': 'research',
                          'title': '科學研究與地質探勘',
                          'subtitle': '大幅減少人員背電池上山的往返風險',
                          'filename': '科學研究與地質探勘.jpg'},
                         {'id': 'roadside',
                          'title': '電動車與道路救援',
                          'subtitle': '偏鄉沒電顧路，免拖吊直接現場補電',
                          'filename': '電動車與道路救援.jpg'}],
        'ctaTitle': '不確定您的場域適合 5kW、80kW 還是 MW 級系統？該選 PEMFC、SOFC 還是複合式配置？',
        'ctaBody': '歡迎提供您的負載需求與使用環境，由崇瀚動能工程團隊為您免費評估最適合的氫能動力配置。',
        'ctaButton': '預約技術諮詢 / 聯繫我們',
        'technologyNav': '核心技術',
        'imagePending': '圖片預留'},
 'en': {'productsTitle': 'We do not compete with the grid on price per kilowatt-hour. We solve the moment when power '
                         'is unavailable.',
        'productsIntro': 'From heavy-lift aerial missions and mobile on-site charging to MW-scale uninterrupted power '
                         'for AI data centers and heavy construction, our PEMFC and SOFC fuel-cell pathways cover the '
                         'full spectrum. When time, safety and zero emissions come first, hydrogen is the more '
                         'efficient answer.',
        'systemsTitle': 'Four core power systems | From aerial missions to MW-scale industrial power',
        'modelLabel': 'Model: ',
        'introLabel': 'Overview: ',
        'highlightsLabel': 'Key features:',
        'products': [{'title': 'Heavy-lift, long-endurance aerial power',
                      'model': 'CHONEX FC-6000 (6kW hydrogen-powered heavy-lift octocopter)',
                      'intro': 'Overcome the weight-versus-endurance limits of conventional lithium batteries and '
                               'substantially extend flight time. Built for high-value industrial inspection, coastal '
                               'and border reconnaissance, long-distance supply delivery and specialized missions.',
                      'highlights': ['Integrated 6kW-class air-cooled fuel-cell stack for substantially longer '
                                     'endurance than conventional lithium batteries',
                                     'Coaxial eight-rotor (X8) heavy-lift architecture for stable operation under '
                                     'demanding weather and payload conditions',
                                     'Dual carbon-fiber hydrogen cylinders and precision stainless-steel hydrogen '
                                     'piping combine low weight with gas-tight safety'],
                      'id': 'fc-6000',
                      'filename': 'CHONEX_FC-6000_八軸無人機正面.jpeg'},
                     {'title': 'Quiet mobile power, ready to roll',
                      'model': 'H2-5000 (5kW portable hydrogen fuel cell generator)',
                      'intro': 'A compact 5kW mobile generator delivering clean, low-noise power with '
                               'no exhaust emissions—only water. Suited to sites with nighttime noise '
                               'restrictions.',
                      'highlights': ['Stable 5kW output in an industrial protective enclosure, ready to move into '
                                     'position',
                                     'Low-noise operation without oily fumes or odors and no direct CO₂ emissions at '
                                     'the point of use',
                                     'An intuitive smart digital monitoring interface with multiple safety '
                                     'protections'],
                      'id': 'h2-5000',
                      'filename': 'H2-5000_5kW發電機.jpeg'},
                     {'title': 'An energy station beyond grid constraints',
                      'model': 'HC-5000 (5kW mobile hydrogen charging station)',
                      'intro': 'Connect generation, storage and last-mile charging without a lengthy fixed-grid '
                               'expansion application. Deliver clean, mobile charging for electric '
                               'vehicles, drone fleets and temporary sites.',
                      'highlights': ['Visible pressure monitoring for dual hydrogen cylinders provides real-time '
                                     'energy status',
                                     'A large smart-control display and standardized charging connector make operation '
                                     'quick and straightforward',
                                     'Highly mobile deployment supports off-grid construction, roadside assistance and '
                                     'outdoor events'],
                      'id': 'mobile-5kw',
                      'filename': '5kW移動式氫能充電樁.jpeg'},
                     {'title': '80kW-to-MW hydrogen fuel cell generator systems (PEMFC / SOFC pathways)',
                      'model': 'H2-80K (80kW hydrogen fuel cell generator for heavy construction and industrial '
                               'backup, modularly scalable to MW capacity)',
                      'intro': 'A modular, plug-and-play architecture supports PEMFC for rapid start/stop and mobile '
                               'backup, and SOFC solid oxide fuel cells for high-efficiency, long-duration baseload '
                               'operation with diverse fuels. Designed for AI data centers, semiconductor backup, '
                               'heavy construction, cold-chain warehousing and disaster-area microgrids, offering a '
                               'quiet, smoke-free backup option alongside diesel generator sets.',
                      'highlights': ['Starting at 80kW, parallel modules scale to MW capacity for heavy loads and '
                                     'large-facility backup',
                                     'PEMFC and SOFC configurations balance immediate emergency response with '
                                     'efficient, long-duration baseload power',
                                     'Plug-and-play distributed power islands avoid lengthy grid expansion and '
                                     'temporary power applications'],
                      'id': 'h2-80k',
                      'filename': 'H2-80K_80kW工地用氫能發電機.jpeg'}],
        'technologyTitle': 'From diverse fuel conversion to power for every setting',
        'technologyIntro': 'CHONEX goes beyond a single generation technology. We integrate PEMFC, SOFC, hybrid '
                           'dual-path architectures and ammonia cracking for hydrogen production, matching fuel '
                           'availability and load profiles with the most economical hydrogen power configuration.',
        'featuresLabel': 'Features: ',
        'usesLabel': 'Primary applications: ',
        'technologies': [{'title': 'PEMFC | Proton exchange membrane fuel cells',
                          'tag': 'Rapid start/stop · Mobile clean power',
                          'features': 'Low-temperature rapid startup, compact size and no direct CO₂ emissions—only '
                                      'water—with highly responsive output under rapidly changing loads.',
                          'uses': 'CHONEX FC-6000 hydrogen UAVs, H2-5000 portable generators, HC-5000 5kW mobile hydrogen '
                                  'chargers, and emergency power for disaster areas and construction sites.',
                          'id': 'pemfc',
                          'code': 'PEMFC'},
                         {'title': 'SOFC | Solid oxide fuel cells',
                          'tag': 'Efficient baseload · Combined cooling, heat and power',
                          'features': 'High electrical efficiency and fuel flexibility, including hydrogen, natural '
                                      'gas and biomass gas/biogas. Waste-heat recovery supports combined heat and '
                                      'power (CHP) or cooling-driven combined cooling, heat and power (CCHP).',
                          'uses': 'H2-80K-to-MW generation systems, CHP for hospitals, hotels and food factories, and '
                                  'stable baseload power for AI data centers and large cold-chain warehouses.',
                          'id': 'sofc',
                          'code': 'SOFC'},
                         {'title': 'SOFC + PEMFC hybrid power system',
                          'tag': 'Stable baseload + Instant peak balancing',
                          'features': 'Combines complementary technologies: SOFC supplies efficient 24-hour baseload '
                                      'power and waste-heat recovery, while PEMFC handles sudden peak loads and rapid '
                                      'emergency startup, substantially improving overall response and equipment life.',
                          'uses': 'AI computing centers with highly variable loads, semiconductor-site microgrids and '
                                  'uninterrupted power cores for large industrial parks.',
                          'id': 'hybrid',
                          'code': 'SOFC + PEMFC'},
                         {'title': 'Ammonia cracking and diverse fuel integration',
                          'tag': 'Beyond high-pressure hydrogen transport limits',
                          'features': 'Uses ammonia (NH₃), which can be liquefied for storage and transport at ambient '
                                      'temperature under modest pressure, as a hydrogen carrier. On-site cracking '
                                      'produces high-purity hydrogen on demand, reducing the barriers to long-distance '
                                      'high-pressure cylinder transport and storage. Also supports power generation '
                                      'from agricultural biogas and biomass gas.',
                          'uses': 'Independent microgrids in ports and on islands, large hydrogen fueling sites, '
                                  'centralized hydrogen supply in industrial parks, and long-term stationary '
                                  'generation.',
                          'id': 'ammonia',
                          'code': 'NH₃ → H₂'}],
        'applicationsButton': 'Explore 12 real-world applications ↓',
        'applicationsTitle': 'When does hydrogen become indispensable?',
        'applicationsIntro': 'Following practical approaches in leading hydrogen markets, hydrogen is not intended to '
                             'compete head-on with inexpensive residential grid power. When outage losses exceed '
                             'electricity costs, grid connections take too long, noise and exhaust cannot meet '
                             'requirements, or repeated battery swaps consume too much labor, these are 12 settings '
                             'where hydrogen makes the difference:',
        'applicationsWallTitle': '12 application scenarios',
        'applications': [{'title': 'Disaster relief and community microgrids',
                          'subtitle': 'When roads and power fail, deploy 80kW to restore light and essential services',
                          'id': 'disaster',
                          'filename': '災難救援與社區微電網.jpg'},
                         {'title': 'AI data centers and semiconductor backup',
                          'subtitle': 'SOFC + PEMFC dual-path MW-scale power insurance without waiting for grid '
                                      'upgrades',
                          'id': 'data-centers',
                          'filename': 'AI資料中心與半導體備援.jpg'},
                         {'title': 'Critical communications and resilient sites',
                          'subtitle': 'Long-duration standby backup when typhoons disrupt communications',
                          'id': 'communications',
                          'filename': '關鍵通訊與高抗災據點.jpg'},
                         {'title': 'Film, live shows and events',
                          'subtitle': 'Quiet, exhaust-free clean power that avoids disturbing '
                                      'neighbors',
                          'id': 'events',
                          'filename': '影視展演與室內密閉空間.jpg'},
                         {'title': 'High-value industrial and energy inspection',
                          'subtitle': 'Move beyond 20-minute battery swaps and extend long-endurance mission '
                                      'efficiency',
                          'id': 'inspection',
                          'filename': '高單價工業與能源巡檢.jpg'},
                         {'title': 'Corporate ESG and heavy green construction',
                          'subtitle': '80kW supports primary loads while HC-5000 5kW chargers move wherever charging is needed',
                          'id': 'construction',
                          'filename': '企業ESG與重型綠色工地.jpg'},
                         {'title': 'High-value agricultural and aquaculture backup',
                          'subtitle': 'The final line of protection for fishpond aeration and greenhouse environmental '
                                      'control',
                          'id': 'agriculture',
                          'filename': '農漁牧業高價值備援.jpg'},
                         {'title': 'Cold-chain warehouses, food trucks and markets',
                          'subtitle': 'Uninterrupted, fume-free power protects fresh food quality and brand experience',
                          'id': 'cold-chain',
                          'filename': '冷鏈倉儲與行動餐車市集.jpg'},
                         {'title': 'Defense, coast guard and quiet border reconnaissance',
                          'subtitle': 'Long-endurance tactical advantages with low noise and a low thermal signature',
                          'id': 'defense',
                          'filename': '國防海巡與邊防靜音偵蒐.jpg'},
                         {'title': 'Premium camping and ecotourism',
                          'subtitle': 'Quiet power that supports leave-no-trace travel without disturbing natural '
                                      'retreats',
                          'id': 'ecotourism',
                          'filename': '頂級露營與生態旅遊.jpg'},
                         {'title': 'Scientific research and geological exploration',
                          'subtitle': 'Substantially reduce the risks of repeated trips carrying batteries into the '
                                      'mountains',
                          'id': 'research',
                          'filename': '科學研究與地質探勘.jpg'},
                         {'title': 'Electric vehicles and roadside assistance',
                          'subtitle': 'Restore power on site in remote areas without towing a stranded vehicle',
                          'id': 'roadside',
                          'filename': '電動車與道路救援.jpg'}],
        'ctaTitle': 'Does your site need 5kW, 80kW or MW-scale power? PEMFC, SOFC or a hybrid configuration?',
        'ctaBody': 'Share your load requirements and operating environment. CHONEX engineers will assess the best '
                   'hydrogen power configuration for your application at no charge.',
        'ctaButton': 'Book a technical consultation / Contact us',
        'technologyNav': 'Technology',
        'imagePending': 'Image placeholder'},
 'ja': {'productsTitle': '電力網と1kWhの価格を競うのではなく、「電気が使えない瞬間」を解決します。',
        'productsIntro': '重量物を運ぶ長時間飛行、現場で移動して使える充電から、AIデータセンターや大型建設現場のMW級無停電電源まで。PEMFCとSOFCの二つの燃料電池技術を網羅し、時間、安全性、ゼロエミッションが最優先となる場面に、より効率的な水素の答えを届けます。',
        'systemsTitle': '4つの主要動力システム｜飛行任務からMW級の産業用主電源まで',
        'modelLabel': '型式：',
        'introLabel': '概要：',
        'highlightsLabel': '主な特長：',
        'products': [{'title': '重量物の長時間飛行を支える動力',
                      'model': 'CHONEX FC-6000（6kW・重量物対応の水素8ロータードローン）',
                      'intro': '従来のリチウム電池で課題となる搭載量と飛行時間の両立に挑み、飛行時間を大幅に延長。高付加価値の産業点検、沿岸・国境監視、長距離物資輸送、特殊任務に向けたシステムです。',
                      'highlights': ['6kW級空冷式燃料電池スタックを統合し、従来のリチウム電池を大きく上回る航続時間を実現',
                                     '同軸8ローター（X8）の重量物対応構成で、厳しい天候や高負荷時の安定性を確保',
                                     'カーボンファイバー製水素容器2本と精密ステンレス配管により、軽量性と高い気密安全性を両立'],
                      'id': 'fc-6000',
                      'filename': 'CHONEX_FC-6000_八軸無人機正面.jpeg'},
                     {'title': '移動してすぐ使える静かな電源',
                      'model': 'H2-5000（5kW可搬型水素発電機）',
                      'intro': 'コンパクトな5kW移動式発電システム。低騒音で排気ガスを出さず、水のみを排出するクリーンな電力を供給し、夜間の騒音規制がある現場に対応します。',
                      'highlights': ['産業用保護筐体に安定した5kW出力を搭載し、移動してすぐに使用可能',
                                     '低騒音で油煙や異臭がなく、使用時にCO₂を直接排出しない運転',
                                     '直感的に操作できるスマートデジタル監視画面と多重安全保護を搭載'],
                      'id': 'h2-5000',
                      'filename': 'H2-5000_5kW發電機.jpeg'},
                     {'title': '電力網の制約を越えるエネルギー拠点',
                      'model': 'HC-5000（5kW移動式水素充電ステーション）',
                      'intro': '発電・蓄電・充電のラストワンマイルを接続。固定式電力網の煩雑な増強申請を行わずに、電動車両、ドローン群、仮設現場へ、移動して充電できるクリーンな電力を提供します。',
                      'highlights': ['水素容器2本の圧力を可視化し、残りのエネルギーをリアルタイムで把握',
                                     '大型スマート制御画面と標準化した充電コネクターで、簡単かつ迅速に操作',
                                     '電力網のない工事現場、ロードサービス、屋外イベントへ柔軟に移動・展開'],
                      'id': 'mobile-5kw',
                      'filename': '5kW移動式氫能充電樁.jpeg'},
                     {'title': '80kW～MW級大型水素発電システム（PEMFC／SOFCの2方式）',
                      'model': 'H2-80K（大型建設現場・産業用バックアップ向け80kW水素発電機／モジュール増設でMW級へ拡張可能）',
                      'intro': 'モジュール式のプラグアンドプレイ構成で、迅速な起動停止と機動的なバックアップを担うPEMFC、ならびに高い発電効率、多様な燃料、長時間の安定したベースロードに適したSOFC（固体酸化物形燃料電池）に対応。AIデータセンター、半導体バックアップ、大型建設現場、コールドチェーン倉庫、被災地のマイクログリッド向けに、騒音や黒煙を抑えた、ディーゼル発電機以外の予備電源の選択肢を提供します。',
                      'highlights': ['80kWから並列接続によりMW級へ拡張し、重負荷や大型施設のバックアップに対応',
                                     'PEMFCとSOFCの構成により、緊急時の即応性と高効率・長時間のベースロードを両立',
                                     'プラグアンドプレイの分散型電力拠点として、長期化する電力網増強や仮設電源申請を回避'],
                      'id': 'h2-80k',
                      'filename': 'H2-80K_80kW工地用氫能發電機.jpeg'}],
        'technologyTitle': '多様な燃料の変換から、あらゆる現場への電力供給まで',
        'technologyIntro': '崇瀚動能は単一の発電機器にとどまらず、PEMFC、SOFC、複合型の2方式構成、アンモニア分解による水素製造を統合。現場の燃料条件と負荷曲線に応じて、経済性に優れた水素電源構成を提案します。',
        'featuresLabel': '特長：',
        'usesLabel': '主な対応先：',
        'technologies': [{'title': 'PEMFC 固体高分子形燃料電池',
                          'tag': '迅速な起動停止・機動的なクリーン電源',
                          'features': '低温で迅速に起動し、コンパクトで、使用時にCO₂を直接排出せず水のみを排出。急激な負荷変動にも極めて高い応答性を備えます。',
                          'uses': 'CHONEX FC-6000水素ドローン、H2-5000可搬型発電機、HC-5000 5kW移動式水素充電ステーション、被災地・建設現場の緊急電源。',
                          'id': 'pemfc',
                          'code': 'PEMFC'},
                         {'title': 'SOFC 固体酸化物形燃料電池',
                          'tag': '高効率ベースロード・冷熱電の三重供給',
                          'features': '発電効率が高く、水素、天然ガス、バイオマスガス・バイオガスなど多様な燃料に対応。排熱回収による熱電併給（CHP）や冷房駆動による冷熱電併給（CCHP）を実現できます。',
                          'uses': 'H2-80K～MW級発電システム、病院・ホテル・食品工場の熱電併給、AIデータセンターや大型冷蔵倉庫の安定したベースロード。',
                          'id': 'sofc',
                          'code': 'SOFC'},
                         {'title': 'SOFC＋PEMFC 複合型ハイブリッド電源システム',
                          'tag': '安定したベースロード＋瞬間的なピーク平準化',
                          'features': 'SOFCが24時間の高効率ベースロード発電と排熱回収を担い、PEMFCが突発的なピーク負荷や緊急時の迅速な起動に対応。相互の特長を組み合わせ、システム全体の応答速度と機器寿命を大幅に向上させます。',
                          'uses': '電力変動の大きいAI計算センター、半導体工場のマイクログリッド、大型工業団地の無停電電源基盤。',
                          'id': 'hybrid',
                          'code': 'SOFC + PEMFC'},
                         {'title': 'アンモニア分解による水素製造と多様な燃料の統合',
                          'tag': '高圧水素の貯蔵・輸送の制約を解消',
                          'features': '常温で軽い加圧により液化して貯蔵・輸送できるアンモニア（NH₃）を水素キャリアとして利用。現場でのアンモニア分解により高純度水素を必要なときに製造し、長距離の高圧水素容器輸送・貯蔵のハードルを大幅に低減します。農畜産由来のバイオガス・バイオマスガスの発電利用にも対応します。',
                          'uses': '港湾・離島の独立型マイクログリッド、大規模水素充填拠点、工業団地の集中水素供給、長期間稼働する定置型発電システム。',
                          'id': 'ammonia',
                          'code': 'NH₃ → H₂'}],
        'applicationsButton': '12の実践用途を見る ↓',
        'applicationsTitle': 'どのような重要な場面で、水素が欠かせないのか？',
        'applicationsIntro': '世界の水素先進国の実践に学び、水素を安価な家庭用電力網と直接競わせるのではなく、「停電損失が電気代を大幅に上回る」「送電線の接続に時間がかかる」「騒音・排気ガスが規制に適合しない」「電池交換の往復に人手と費用がかかる」場面に活用します。水素が真価を発揮する12の重要な用途をご紹介します。',
        'applicationsWallTitle': '12の用途シナリオ',
        'applications': [{'title': '災害救援と地域マイクログリッド',
                          'subtitle': '道路・電力の途絶時に80kWを投入し、被災地とライフラインを照らす',
                          'id': 'disaster',
                          'filename': '災難救援與社區微電網.jpg'},
                         {'title': 'AIデータセンターと半導体のバックアップ',
                          'subtitle': 'SOFC＋PEMFCの2方式で、電力網増強を待たないMW級の無停電対策',
                          'id': 'data-centers',
                          'filename': 'AI資料中心與半導體備援.jpg'},
                         {'title': '重要通信と耐災害拠点',
                          'subtitle': '台風による通信途絶にも備える、長時間待機のバックアップ防衛線',
                          'id': 'communications',
                          'filename': '關鍵通訊與高抗災據點.jpg'},
                         {'title': '映像制作・公演・イベント',
                          'subtitle': '排気ガスゼロ・低騒音で、近隣に配慮した電力',
                          'id': 'events',
                          'filename': '影視展演與室內密閉空間.jpg'},
                         {'title': '高付加価値の産業・エネルギー点検',
                          'subtitle': '20分ごとの電池交換から解放し、長時間任務の効率を大幅に向上',
                          'id': 'inspection',
                          'filename': '高單價工業與能源巡檢.jpg'},
                         {'title': '企業ESGと大型グリーン建設現場',
                          'subtitle': '80kWが主要負荷を担い、HC-5000 5kW充電設備は必要な場所へ移動',
                          'id': 'construction',
                          'filename': '企業ESG與重型綠色工地.jpg'},
                         {'title': '農林水産・畜産の重要設備バックアップ',
                          'subtitle': '養殖池の水車と温室環境制御を守る最後の防衛線',
                          'id': 'agriculture',
                          'filename': '農漁牧業高價值備援.jpg'},
                         {'title': 'コールドチェーン倉庫と移動販売・市場',
                          'subtitle': '油煙臭のない無停電電源で、生鮮品の品質とブランド価値を守る',
                          'id': 'cold-chain',
                          'filename': '冷鏈倉儲與行動餐車市集.jpg'},
                         {'title': '防衛・海上警備・国境の静音偵察',
                          'subtitle': '低騒音・低熱源による長時間任務の戦術的優位性',
                          'id': 'defense',
                          'filename': '國防海巡與邊防靜音偵蒐.jpg'},
                         {'title': '高級キャンプとエコツーリズム',
                          'subtitle': '自然に痕跡を残さず、静かな秘境を乱さない電力',
                          'id': 'ecotourism',
                          'filename': '頂級露營與生態旅遊.jpg'},
                         {'title': '科学研究と地質調査',
                          'subtitle': '電池を背負って山を往復する人員のリスクを大幅に低減',
                          'id': 'research',
                          'filename': '科學研究與地質探勘.jpg'},
                         {'title': '電気自動車とロードサービス',
                          'subtitle': '地方での電欠にも、けん引せず現場で直接充電',
                          'id': 'roadside',
                          'filename': '電動車與道路救援.jpg'}],
        'ctaTitle': '現場に適した電源は5kW、80kW、それともMW級？ PEMFC、SOFC、複合型のどれを選ぶべきでしょうか？',
        'ctaBody': '負荷要件と使用環境をお知らせください。崇瀚動能の技術チームが、最適な水素電源構成を無料で評価します。',
        'ctaButton': '技術相談を予約する／お問い合わせ',
        'technologyNav': 'コア技術',
        'imagePending': '画像予定位置'}}
for language, data in SYNC_CONTENT.items():
    T[language]['nav'] = [(T[language]['navtext'][0], 'about'), (T[language]['navtext'][1], 'products'),
                          (data['technologyNav'], 'technology'), (T[language]['navtext'][2], 'applications'),
                          (T[language]['navtext'][3], 'news')]

# Independent overview routes; detailed catalog and inquiry options keep their six categories.
OVERVIEW_META = {
 'zh': ('產品與解決方案｜崇瀚動能 CHONEX', 'CHONEX FC-6000、H2-5000、HC-5000 移動式氫能充電樁與 H2-80K 四大核心動力系統。', '核心技術與能源轉化路線｜崇瀚動能 CHONEX', 'PEMFC、SOFC、SOFC＋PEMFC 複合系統與氨裂解產氫技術路線。'),
 'en': ('Products & Solutions | CHONEX POWER', 'Four core power systems: CHONEX FC-6000, H2-5000, HC-5000 mobile hydrogen charging stations and H2-80K.', 'Technology & Energy Pathways | CHONEX POWER', 'PEMFC, SOFC, SOFC + PEMFC hybrid systems and ammonia cracking for hydrogen production.'),
 'ja': ('製品・ソリューション｜CHONEX POWER', 'CHONEX FC-6000、H2-5000、HC-5000 移動式水素充電ステーション、H2-80Kの4つの動力システム。', 'コア技術・エネルギー変換｜CHONEX POWER', 'PEMFC、SOFC、SOFC＋PEMFC複合システム、アンモニア分解による水素製造。')}
for language, values in OVERVIEW_META.items():
    T[language]['pages']['products'] = dict(title=values[0], desc=values[1])
    T[language]['pages']['technology'] = dict(title=values[2], desc=values[3])


# 2026-12-17: Application wall B, exact user copy and localized equivalents.
APPLICATION_B = {'brand': 'CHONEX POWER | 崇瀚動能',
 'zh': {'label': 'APPLICATIONS',
        'title': '產業應用｜哪些關鍵時刻，氫能無可取代？',
        'intro': '參考全球氫能領先國家的實戰邏輯——沒有人拿氫能去跟便宜的民生電網硬碰硬。當「停電損失遠高於電費」、「等待電網拉線太久」、「噪音廢氣無法合規」，或「人員來回換電池成本太高」時，以下是氫能真正無可取代的 '
                 '12 大關鍵場域。',
        'cards': [{'title': '災難救援與社區微電網 ↗',
                   'subtitle': '斷路斷電時，80kW 進駐即點亮災區與生命線。',
                   'equipment': 'H2-80K／H2-5000／HC-5000 移動式氫能充電樁',
                   'id': 'disaster',
                   'filename': '災難救援與社區微電網.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-80k'},
                  {'title': 'AI 資料中心與半導體備援 ↗',
                   'subtitle': 'SOFC＋PEMFC 雙軌配置，免等電網升級的 MW 級不斷電保險。',
                   'equipment': 'H2-80K～MW 級機組／SOFC＋PEMFC',
                   'id': 'data-centers',
                   'filename': 'AI資料中心與半導體備援.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-hybrid'},
                  {'title': '關鍵通訊與高抗災據點 ↗',
                   'subtitle': '颱風斷網也不怕，長時間穩定待機的備援防線。',
                   'equipment': '氫燃料電池發電機／微電網整合',
                   'id': 'communications',
                   'filename': '關鍵通訊與高抗災據點.jpg',
                   'targetPage': 'microgrid',
                   'targetAnchor': ''},
                  {'title': '影視展演與大型活動 ↗',
                   'subtitle': '零廢氣、低噪音，不擾民的潔淨電力。',
                   'equipment': 'H2-5000／氫能設備租賃服務',
                   'caption': '展會紀錄｜2026.10｜台北｜台灣國際智慧能源週會場',
                   'id': 'events',
                   'filename': '影視展演與室內密閉空間.jpg',
                   'targetPage': 'rental',
                   'targetAnchor': ''},
                  {'title': '高單價工業與能源巡檢 ↗',
                   'subtitle': '告別 20 分鐘換電，大幅延伸長航時任務效率。',
                   'equipment': 'CHONEX FC-6000 無人機',
                   'id': 'inspection',
                   'filename': '高單價工業與能源巡檢.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-fc-6000'},
                  {'title': '企業 ESG 與重型綠色工地 ↗',
                   'subtitle': '80kW 扛下主力負載，HC-5000 5kW 充電樁隨推隨充，免拉臨時電線。',
                   'equipment': 'H2-80K／HC-5000 5kW 移動式氫能充電樁',
                   'id': 'construction',
                   'filename': '企業ESG與重型綠色工地.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-80k'},
                  {'title': '農漁牧業高價值備援 ↗',
                   'subtitle': '守住魚塭水車與溫室環控的最後防線。',
                   'equipment': 'H2-5000／SOFC 沼氣生質能整合',
                   'id': 'agriculture',
                   'filename': '農漁牧業高價值備援.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-sofc'},
                  {'title': '冷鏈倉儲與行動餐車市集 ↗',
                   'subtitle': '零油煙味不斷電，守住生鮮品質與品牌質感。',
                   'equipment': 'H2-5000／H2-80K',
                   'id': 'cold-chain',
                   'filename': '冷鏈倉儲與行動餐車市集.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-5000'},
                  {'title': '國防、海巡與邊防靜音偵蒐 ↗',
                   'subtitle': '低噪音、低熱源的長航時戰術優勢。',
                   'equipment': 'CHONEX FC-6000／氫能微電網',
                   'id': 'defense',
                   'filename': '國防海巡與邊防靜音偵蒐.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-fc-6000'},
                  {'title': '頂級露營與生態旅遊 ↗',
                   'subtitle': '落實無痕山林，不擾亂秘境的安靜電力。',
                   'equipment': 'H2-5000／氫能設備租賃服務',
                   'id': 'ecotourism',
                   'filename': '頂級露營與生態旅遊.jpg',
                   'targetPage': 'rental',
                   'targetAnchor': ''},
                  {'title': '科學研究與地質探勘 ↗',
                   'subtitle': '大幅減少人員背電池上山的往返風險。',
                   'equipment': '可攜式氫能發電系統／氨裂解供氫',
                   'id': 'research',
                   'filename': '科學研究與地質探勘.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-ammonia'},
                  {'title': '電動車與道路救援 ↗',
                   'subtitle': '偏鄉沒電顧路，免拖吊直接現場補電。',
                   'equipment': 'HC-5000 5kW 移動式氫能充電樁',
                   'id': 'roadside',
                   'filename': '電動車與道路救援.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-mobile-5kw'}],
        'contactLabel': 'CONTACT',
        'contactTitle': '不確定您的場域適合 5kW、80kW 還是 MW 級系統？',
        'contactIntro': '請提供使用地點、負載需求與使用期間，由崇瀚動能工程團隊為您免費評估最適合的 PEMFC、SOFC 或複合式氫能動力配置。',
        'actions': ['設備採購 ↗', '設備租賃 ↗', '客製化能源專案 ↗', 'OEM／ODM 合作 ↗', '國際代理與通路合作 ↗']},
 'en': {'label': 'APPLICATIONS',
        'title': 'Industry applications | When does hydrogen become indispensable?',
        'intro': 'Following practical approaches in leading hydrogen markets, hydrogen is not intended to compete '
                 'head-on with inexpensive residential grid power. When outage losses exceed electricity costs, '
                 'grid connections take too long, noise and exhaust cannot meet requirements, or repeated battery '
                 'swaps consume too much labor, these are 12 settings where hydrogen makes the difference.',
        'cards': [{'title': 'Disaster relief and community microgrids ↗',
                   'subtitle': 'When roads and power fail, deploy 80kW to restore light and essential services.',
                   'equipment': 'H2-80K / H2-5000 / HC-5000 mobile hydrogen charging station',
                   'id': 'disaster',
                   'filename': '災難救援與社區微電網.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-80k'},
                  {'title': 'AI data centers and semiconductor backup ↗',
                   'subtitle': 'SOFC + PEMFC dual-path MW-scale power insurance without waiting for grid '
                               'upgrades.',
                   'equipment': 'H2-80K-to-MW systems / SOFC + PEMFC',
                   'id': 'data-centers',
                   'filename': 'AI資料中心與半導體備援.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-hybrid'},
                  {'title': 'Critical communications and resilient sites ↗',
                   'subtitle': 'Long-duration, stable standby backup—even when typhoons disrupt communications.',
                   'equipment': 'Hydrogen fuel cell generators / Microgrid integration',
                   'id': 'communications',
                   'filename': '關鍵通訊與高抗災據點.jpg',
                   'targetPage': 'microgrid',
                   'targetAnchor': ''},
                  {'title': 'Film, live shows and events ↗',
                   'subtitle': 'Quiet, exhaust-free clean power that avoids disturbing '
                               'neighbors.',
                   'equipment': 'H2-5000 / Hydrogen equipment rental',
                   'caption': 'Exhibition record | 2026.10 | Taipei | Energy Taiwan exhibition venue',
                   'id': 'events',
                   'filename': '影視展演與室內密閉空間.jpg',
                   'targetPage': 'rental',
                   'targetAnchor': ''},
                  {'title': 'High-value industrial and energy inspection ↗',
                   'subtitle': 'Move beyond 20-minute battery swaps and extend long-endurance mission efficiency.',
                   'equipment': 'CHONEX FC-6000 UAV',
                   'id': 'inspection',
                   'filename': '高單價工業與能源巡檢.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-fc-6000'},
                  {'title': 'Corporate ESG and heavy green construction ↗',
                   'subtitle': '80kW supports primary loads while HC-5000 5kW chargers move into position, without '
                               'temporary power cables.',
                   'equipment': 'H2-80K / HC-5000 5kW mobile hydrogen charging station',
                   'id': 'construction',
                   'filename': '企業ESG與重型綠色工地.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-80k'},
                  {'title': 'High-value agricultural and aquaculture backup ↗',
                   'subtitle': 'The final line of protection for fishpond aeration and greenhouse environmental '
                               'control.',
                   'equipment': 'H2-5000 / SOFC biogas and biomass integration',
                   'id': 'agriculture',
                   'filename': '農漁牧業高價值備援.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-sofc'},
                  {'title': 'Cold-chain warehouses, food trucks and markets ↗',
                   'subtitle': 'Uninterrupted, fume-free power protects fresh food quality and brand experience.',
                   'equipment': 'H2-5000 / H2-80K',
                   'id': 'cold-chain',
                   'filename': '冷鏈倉儲與行動餐車市集.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-5000'},
                  {'title': 'Defense, coast guard and quiet border reconnaissance ↗',
                   'subtitle': 'Long-endurance tactical advantages with low noise and a low thermal signature.',
                   'equipment': 'CHONEX FC-6000 / Hydrogen microgrids',
                   'id': 'defense',
                   'filename': '國防海巡與邊防靜音偵蒐.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-fc-6000'},
                  {'title': 'Premium camping and ecotourism ↗',
                   'subtitle': 'Quiet power that supports leave-no-trace travel without disturbing natural '
                               'retreats.',
                   'equipment': 'H2-5000 / Hydrogen equipment rental',
                   'id': 'ecotourism',
                   'filename': '頂級露營與生態旅遊.jpg',
                   'targetPage': 'rental',
                   'targetAnchor': ''},
                  {'title': 'Scientific research and geological exploration ↗',
                   'subtitle': 'Substantially reduce the risks of repeated trips carrying batteries into the '
                               'mountains.',
                   'equipment': 'Portable hydrogen generation / Ammonia cracking for hydrogen supply',
                   'id': 'research',
                   'filename': '科學研究與地質探勘.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-ammonia'},
                  {'title': 'Electric vehicles and roadside assistance ↗',
                   'subtitle': 'Restore power on site in remote areas without towing a stranded vehicle.',
                   'equipment': 'HC-5000 5kW mobile hydrogen charging station',
                   'id': 'roadside',
                   'filename': '電動車與道路救援.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-mobile-5kw'}],
        'contactLabel': 'CONTACT',
        'contactTitle': 'Does your site need 5kW, 80kW or MW-scale power?',
        'contactIntro': 'Share your location, load requirements and operating period. CHONEX engineers will '
                        'assess the best PEMFC, SOFC or hybrid hydrogen power configuration for your '
                        'application at no charge.',
        'actions': ['Equipment purchase ↗',
                    'Equipment rental ↗',
                    'Custom energy projects ↗',
                    'OEM / ODM cooperation ↗',
                    'International distribution and channel partnerships ↗']},
 'ja': {'label': 'APPLICATIONS',
        'title': '産業用途｜どのような重要な場面で、水素が欠かせないのか？',
        'intro': '世界の水素先進国の実践に学び、水素を安価な家庭用電力網と直接競わせるのではなく、「停電損失が電気代を大幅に上回る」「送電線の接続に時間がかかる」「騒音・排気ガスが規制に適合しない」「電池交換の往復に人手と費用がかかる」場面に活用します。水素が真価を発揮する12の重要な用途をご紹介します。',
        'cards': [{'title': '災害救援と地域マイクログリッド ↗',
                   'subtitle': '道路・電力の途絶時に80kWを投入し、被災地とライフラインを照らす。',
                   'equipment': 'H2-80K／H2-5000／HC-5000 移動式水素充電ステーション',
                   'id': 'disaster',
                   'filename': '災難救援與社區微電網.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-80k'},
                  {'title': 'AIデータセンターと半導体のバックアップ ↗',
                   'subtitle': 'SOFC＋PEMFCの2方式で、電力網増強を待たないMW級の無停電対策。',
                   'equipment': 'H2-80K～MW級システム／SOFC＋PEMFC',
                   'id': 'data-centers',
                   'filename': 'AI資料中心與半導體備援.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-hybrid'},
                  {'title': '重要通信と耐災害拠点 ↗',
                   'subtitle': '台風による通信途絶にも備える、長時間安定待機のバックアップ防衛線。',
                   'equipment': '水素燃料電池発電機／マイクログリッド統合',
                   'id': 'communications',
                   'filename': '關鍵通訊與高抗災據點.jpg',
                   'targetPage': 'microgrid',
                   'targetAnchor': ''},
                  {'title': '映像制作・公演・イベント ↗',
                   'subtitle': '排気ガスゼロ・低騒音で、近隣に配慮した電力。',
                   'equipment': 'H2-5000／水素設備レンタル',
                   'caption': '展示会記録｜2026.10｜台北｜台湾国際スマートエネルギー展会場',
                   'id': 'events',
                   'filename': '影視展演與室內密閉空間.jpg',
                   'targetPage': 'rental',
                   'targetAnchor': ''},
                  {'title': '高付加価値の産業・エネルギー点検 ↗',
                   'subtitle': '20分ごとの電池交換から解放し、長時間任務の効率を大幅に向上。',
                   'equipment': 'CHONEX FC-6000ドローン',
                   'id': 'inspection',
                   'filename': '高單價工業與能源巡檢.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-fc-6000'},
                  {'title': '企業ESGと大型グリーン建設現場 ↗',
                   'subtitle': '80kWが主要負荷を担い、HC-5000 5kW充電設備は必要な場所へ移動。仮設電線も不要。',
                   'equipment': 'H2-80K／HC-5000 5kW移動式水素充電ステーション',
                   'id': 'construction',
                   'filename': '企業ESG與重型綠色工地.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-80k'},
                  {'title': '農林水産・畜産の重要設備バックアップ ↗',
                   'subtitle': '養殖池の水車と温室環境制御を守る最後の防衛線。',
                   'equipment': 'H2-5000／SOFCバイオガス・バイオマス統合',
                   'id': 'agriculture',
                   'filename': '農漁牧業高價值備援.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-sofc'},
                  {'title': 'コールドチェーン倉庫と移動販売・市場 ↗',
                   'subtitle': '油煙臭のない無停電電源で、生鮮品の品質とブランド価値を守る。',
                   'equipment': 'H2-5000／H2-80K',
                   'id': 'cold-chain',
                   'filename': '冷鏈倉儲與行動餐車市集.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-h2-5000'},
                  {'title': '防衛・海上警備・国境の静音偵察 ↗',
                   'subtitle': '低騒音・低熱源による長時間任務の戦術的優位性。',
                   'equipment': 'CHONEX FC-6000／水素マイクログリッド',
                   'id': 'defense',
                   'filename': '國防海巡與邊防靜音偵蒐.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-fc-6000'},
                  {'title': '高級キャンプとエコツーリズム ↗',
                   'subtitle': '自然に痕跡を残さず、静かな秘境を乱さない電力。',
                   'equipment': 'H2-5000／水素設備レンタル',
                   'id': 'ecotourism',
                   'filename': '頂級露營與生態旅遊.jpg',
                   'targetPage': 'rental',
                   'targetAnchor': ''},
                  {'title': '科学研究と地質調査 ↗',
                   'subtitle': '電池を背負って山を往復する人員のリスクを大幅に低減。',
                   'equipment': '可搬型水素発電システム／アンモニア分解による水素供給',
                   'id': 'research',
                   'filename': '科學研究與地質探勘.jpg',
                   'targetPage': 'technology',
                   'targetAnchor': '#technology-ammonia'},
                  {'title': '電気自動車とロードサービス ↗',
                   'subtitle': '地方での電欠にも、けん引せず現場で直接充電。',
                   'equipment': 'HC-5000 5kW移動式水素充電ステーション',
                   'id': 'roadside',
                   'filename': '電動車與道路救援.jpg',
                   'targetPage': 'products',
                   'targetAnchor': '#system-mobile-5kw'}],
        'contactLabel': 'CONTACT',
        'contactTitle': '現場に適した電源は5kW、80kW、それともMW級でしょうか？',
        'contactIntro': '使用場所、負荷要件、使用期間をお知らせください。崇瀚動能の技術チームが、最適なPEMFC、SOFCまたは複合型水素電源構成を無料で評価します。',
        'actions': ['設備購入 ↗', '設備レンタル ↗', '個別エネルギー案件 ↗', 'OEM／ODM協力 ↗', '海外代理店・販売パートナー ↗']}}
for language in ('zh','en','ja'):
    SYNC_CONTENT[language]['applicationsTitle'] = APPLICATION_B[language]['title']
    SYNC_CONTENT[language]['applicationsIntro'] = APPLICATION_B[language]['intro']

for language, values in {
 'zh': ('產業應用｜CHONEX POWER | 崇瀚動能', '崇瀚動能 12 大氫能應用情境：災難救援、AI 資料中心、通訊備援、工業巡檢、綠色工地、冷鏈與移動補能，依場域選擇對應設備並洽詢工程團隊。'),
 'en': ('Industry applications | CHONEX POWER | 崇瀚動能', 'Explore 12 hydrogen applications, from disaster relief and AI data centers to industrial inspection, construction, cold chains and mobile charging. Compare the equipment matched to each scenario.'),
 'ja': ('業界別の用途｜CHONEX POWER | 崇瀚動能', '災害救援、AIデータセンター、重要通信、産業点検、建設現場、コールドチェーン、移動式充電など、12の水素活用シナリオと対応設備をご紹介します。')
}.items():
    T[language]['pages']['applications'].update(title=values[0], desc=values[1])


# 2026-12-17: complete six-item News copy supplied by the user.
NEWS_CONTENT = {'zh': {'label': 'NEWS',
        'title': '最新消息與技術實績',
        'intro': '從國際展會交流、日本買家來訪、實機試飛報導，到第二代氫能產品線與 HC-5000 移動式氫能充電樁發表，回顧崇瀚動能的研發與合作紀錄。',
        'items': [{'date': '2026-12',
                   'category': '技術里程碑',
                   'title': '產品線全面邁入第二代，佈局 80kW～MW 級與 SOFC 雙軌架構',
                   'body': '繼第一代 4kW 無人機與 3kW 發電機後，全面升級推出 CHONEX FC-6000（6kW 八軸重載氫能無人機）與 H2-5000（5kW '
                           '可攜式氫能發電機），並同步啟動 H2-80K（80kW～MW 級）大型機組規劃，導入 PEMFC 與 SOFC 雙技術路線，對應 AI '
                           '資料中心、半導體備援與重型綠色工地需求。',
                   'filename': 'H2-80K與第二代產品線概念圖.jpg',
                   'alt': 'H2-80K 與第二代氫能產品線概念示意',
                   'placeholder': '概念圖預留'},
                  {'date': '2026-11',
                   'category': '產品發表',
                   'title': '首台 5kW 移動式氫能充電樁 HC-5000 正式發表',
                   'body': '由母公司上元先進精密製造支持、崇瀚動能完成系統整合，推出整合可視化雙儲氫瓶壓力監測與大螢幕智慧控管介面的 HC-5000 移動式氫能充電樁，打通無電網工地、道路救援與臨時場域的最後一哩補能。',
                   'filename': '5kW移動式氫能充電樁.jpeg',
                   'alt': 'HC-5000 5kW 移動式氫能充電樁',
                   'placeholder': '圖片預留'},
                  {'date': '2026-10',
                   'category': '展會紀錄',
                   'title': '台灣國際智慧能源週回顧',
                   'body': '回顧台北展會現場實況，與各界產業夥伴交流氫能發電、移動供電及設備租賃在不同場域的落地應用。',
                   'filename': '展會紀錄_202610_台北智慧能源週.jpg',
                   'alt': '台灣國際智慧能源週會場',
                   'placeholder': '圖片預留',
                   'caption': '展會紀錄｜2026.10｜台北｜台灣國際智慧能源週會場'},
                  {'date': '2026-05-13',
                   'category': '國際交流',
                   'title': '日本 REALIZE 株式會社社長來訪',
                   'body': '日本 REALIZE 株式會社社長率團來訪，現場展示氫能發電機、氫能無人機與無人機馬達，並就氫能技術與台日市場合作進行深度交流。',
                   'filename': '日本REALIZE株式會社社長來訪.jpg',
                   'alt': '日本 REALIZE 株式會社社長來訪紀錄',
                   'placeholder': '圖片預留'},
                  {'date': '2026-03-12',
                   'category': '媒體報導',
                   'title': '第一代 4kW 氫能多軸無人機完成實機試飛',
                   'body': '團隊自主開發整合的第一代 4kW 氫能多軸無人機完成實機試飛，相關研發成果獲《工商時報》專題報導。',
                   'filename': '工商時報_第一代4kW無人機與3kW發電機合照.jpg',
                   'alt': '第一代 4kW 氫能無人機與 3kW 氫能發電機合照',
                   'placeholder': '圖片預留',
                   'button': '閱讀工商時報報導 ↗'},
                  {'date': '2026-02-18',
                   'category': '展會紀錄',
                   'title': '無人機馬達於日本京都展會展示',
                   'body': '無人機無刷馬達系列於日本京都展會進行實機運轉展示，與國際買家交流高效率動力系統整合方案。',
                   'filename': '日本京都展會_無人機馬達展示.jpg',
                   'alt': '日本京都展會無人機馬達展示',
                   'placeholder': '圖片預留'}],
        'contactLabel': 'CONTACT',
        'contactTitle': '技術詢價與合作洽談',
        'contactIntro': '請提供使用地點、負載需求、使用期間或感興趣的機型（如 CHONEX FC-6000、H2-5000、HC-5000 5kW 移動式氫能充電樁或 H2-80K），方便工程團隊為您快速評估。',
        'actions': ['設備採購 ↗', '設備租賃 ↗', '客製化能源專案 ↗', 'OEM／ODM 合作 ↗', '國際代理與通路合作 ↗']},
 'en': {'label': 'NEWS',
        'title': 'News & technical achievements',
        'intro': 'Explore CHONEX research and cooperation milestones, from international exhibitions, Japanese '
                 'buyer visits and reported flight tests to our second-generation hydrogen product line and '
                 'the launch of the HC-5000 mobile hydrogen charging station.',
        'items': [{'category': 'Technical milestone',
                   'title': 'Second-generation products and plans for 80kW-to-MW systems with PEMFC and SOFC '
                            'pathways',
                   'body': 'Following the first-generation 4kW UAV and 3kW generator, CHONEX introduces the '
                           'FC-6000, a 6kW hydrogen-powered heavy-lift octocopter, and the H2-5000, a 5kW '
                           'portable hydrogen fuel cell generator. Planning has also begun for H2-80K large-scale '
                           'systems from 80kW to MW capacity, incorporating PEMFC and SOFC pathways for AI data '
                           'centers, semiconductor backup and heavy green construction sites.',
                   'alt': 'Concept illustration of H2-80K and the second-generation hydrogen product line',
                   'placeholder': 'Concept image placeholder',
                   'date': '2026-12',
                   'filename': 'H2-80K與第二代產品線概念圖.jpg'},
                  {'category': 'Product launch',
                   'title': 'CHONEX launches the HC-5000, its first 5kW mobile hydrogen charging station',
                   'body': 'Supported by precision manufacturing at parent company HiPrime Advanced and '
                           'integrated by CHONEX, the HC-5000 mobile hydrogen charging station combines visible pressure '
                           'monitoring for dual hydrogen cylinders with a large smart-control display. It closes '
                           'the last-mile charging gap at off-grid construction sites, roadside assistance '
                           'locations and temporary sites.',
                   'alt': 'HC-5000 5kW mobile hydrogen charging station',
                   'placeholder': 'Image placeholder',
                   'date': '2026-11',
                   'filename': '5kW移動式氫能充電樁.jpeg'},
                  {'category': 'Exhibition record',
                   'title': 'Energy Taiwan in review',
                   'body': 'A look back at the Taipei exhibition, where industry partners discussed practical '
                           'applications for hydrogen generation, mobile power and equipment rental across '
                           'different settings.',
                   'alt': 'Energy Taiwan exhibition venue',
                   'placeholder': 'Image placeholder',
                   'caption': 'Exhibition record | 2026.10 | Taipei | Energy Taiwan exhibition venue',
                   'date': '2026-10',
                   'filename': '展會紀錄_202610_台北智慧能源週.jpg'},
                  {'category': 'International exchange',
                   'title': 'President of Japan’s REALIZE visits CHONEX',
                   'body': 'The president of REALIZE led a Japanese delegation to visit CHONEX. Hydrogen fuel '
                           'cell generators, hydrogen UAVs and drone motors were demonstrated on site, followed '
                           'by in-depth discussions on hydrogen technology and Taiwan–Japan market cooperation.',
                   'alt': 'Visit by the president of REALIZE, Japan',
                   'placeholder': 'Image placeholder',
                   'date': '2026-05-13',
                   'filename': '日本REALIZE株式會社社長來訪.jpg'},
                  {'category': 'Media coverage',
                   'title': 'First-generation 4kW hydrogen multirotor completes flight testing',
                   'body': 'The first-generation 4kW hydrogen multirotor, independently developed and integrated '
                           'by the team, completed flight testing. The research and development results were '
                           'featured in the Commercial Times.',
                   'alt': 'First-generation 4kW hydrogen UAV and 3kW hydrogen fuel cell generator',
                   'placeholder': 'Image placeholder',
                   'button': 'Read the Commercial Times report ↗',
                   'date': '2026-03-12',
                   'filename': '工商時報_第一代4kW無人機與3kW發電機合照.jpg'},
                  {'category': 'Exhibition record',
                   'title': 'Drone motors demonstrated at a Kyoto exhibition',
                   'body': 'CHONEX brushless drone motors were demonstrated in operation at an exhibition in '
                           'Kyoto, Japan, with international buyers discussing efficient propulsion system '
                           'integration.',
                   'alt': 'Drone motor demonstration at a Kyoto exhibition',
                   'placeholder': 'Image placeholder',
                   'date': '2026-02-18',
                   'filename': '日本京都展會_無人機馬達展示.jpg'}],
        'contactLabel': 'CONTACT',
        'contactTitle': 'Technical inquiries and cooperation',
        'contactIntro': 'Share your location, load requirements, operating period or the model you are interested '
                        'in—such as CHONEX FC-6000, H2-5000, the HC-5000 5kW mobile charging station or H2-80K—to help our '
                        'engineering team assess your request quickly.',
        'actions': ['Equipment purchase ↗',
                    'Equipment rental ↗',
                    'Custom energy projects ↗',
                    'OEM / ODM cooperation ↗',
                    'International distribution and channel partnerships ↗']},
 'ja': {'label': 'NEWS',
        'title': 'ニュース・技術実績',
        'intro': '国際展示会での交流、日本のバイヤーの来訪、実機飛行試験の報道から、第2世代の水素製品ラインと移動式水素充電ステーション「HC-5000」の発表まで、崇瀚動能の研究開発・協力の歩みをご紹介します。',
        'items': [{'category': '技術マイルストーン',
                   'title': '製品ラインが第2世代へ。80kW～MW級とSOFCの2方式構成を計画',
                   'body': '第1世代の4kWドローンと3kW発電機に続き、CHONEX '
                           'FC-6000（6kW・重量物対応の水素8ロータードローン）とH2-5000（5kW可搬型水素燃料電池発電機）へ全面的に進化。同時にH2-80K（80kW～MW級）大型システムの計画を開始し、PEMFCとSOFCの2方式を導入して、AIデータセンター、半導体バックアップ、大型グリーン建設現場の需要に対応します。',
                   'alt': 'H2-80Kと第2世代水素製品ラインのコンセプト図',
                   'placeholder': 'コンセプト画像予定位置',
                   'date': '2026-12',
                   'filename': 'H2-80K與第二代產品線概念圖.jpg'},
                  {'category': '製品発表',
                   'title': '初の5kW移動式水素充電ステーション「HC-5000」を正式発表',
                   'body': '親会社である上元先進の精密製造と崇瀚動能のシステム統合により、水素容器2本の圧力可視化と大型スマート制御画面を備えた移動式水素充電ステーション「HC-5000」を発表。電力網のない工事現場、ロードサービス、仮設現場のラストワンマイル充電をつなぎます。',
                   'alt': 'HC-5000 5kW移動式水素充電ステーション',
                   'placeholder': '画像予定位置',
                   'date': '2026-11',
                   'filename': '5kW移動式氫能充電樁.jpeg'},
                  {'category': '展示会記録',
                   'title': '台湾国際スマートエネルギー展を振り返って',
                   'body': '台北の展示会場を振り返り、さまざまな産業パートナーと、水素発電、移動電源、設備レンタルを各現場へ導入する方法について交流しました。',
                   'alt': '台湾国際スマートエネルギー展会場',
                   'placeholder': '画像予定位置',
                   'caption': '展示会記録｜2026.10｜台北｜台湾国際スマートエネルギー展会場',
                   'date': '2026-10',
                   'filename': '展會紀錄_202610_台北智慧能源週.jpg'},
                  {'category': '国際交流',
                   'title': '日本のREALIZE株式会社社長が来訪',
                   'body': '日本のREALIZE株式会社社長が一行を率いて来訪。水素燃料電池発電機、水素ドローン、ドローン用モーターを現場で展示し、水素技術と日台市場での協力について踏み込んだ意見交換を行いました。',
                   'alt': '日本のREALIZE株式会社社長の来訪記録',
                   'placeholder': '画像予定位置',
                   'date': '2026-05-13',
                   'filename': '日本REALIZE株式會社社長來訪.jpg'},
                  {'category': 'メディア報道',
                   'title': '第1世代4kW水素マルチロータードローンが実機飛行試験を完了',
                   'body': 'チームが独自に開発・統合した第1世代4kW水素マルチロータードローンが実機飛行試験を完了し、その研究開発成果が工商時報の特集で紹介されました。',
                   'alt': '第1世代4kW水素ドローンと3kW水素燃料電池発電機',
                   'placeholder': '画像予定位置',
                   'button': '工商時報の記事を読む ↗',
                   'date': '2026-03-12',
                   'filename': '工商時報_第一代4kW無人機與3kW發電機合照.jpg'},
                  {'category': '展示会記録',
                   'title': 'ドローン用モーターを日本・京都の展示会で展示',
                   'body': 'ドローン用ブラシレスモーターシリーズを日本・京都の展示会で実際に運転して展示し、海外バイヤーと高効率動力システムの統合について交流しました。',
                   'alt': '日本・京都の展示会におけるドローン用モーター展示',
                   'placeholder': '画像予定位置',
                   'date': '2026-02-18',
                   'filename': '日本京都展會_無人機馬達展示.jpg'}],
        'contactLabel': 'CONTACT',
        'contactTitle': '技術相談・協力に関するお問い合わせ',
        'contactIntro': '使用場所、負荷要件、使用期間、ご関心のある機種（CHONEX '
                        'FC-6000、H2-5000、HC-5000 5kW移動式水素充電ステーション、H2-80Kなど）をお知らせください。技術チームが迅速に評価します。',
        'actions': ['設備購入 ↗', '設備レンタル ↗', '個別エネルギー案件 ↗', 'OEM／ODM協力 ↗', '海外代理店・販売パートナー ↗']}}
for language, data in NEWS_CONTENT.items():
    T[language]['news_h'] = data['title']
    T[language]['news_intro'] = data['intro']
    T[language]['pages']['news'].update(title=data['title']+'｜CHONEX POWER | 崇瀚動能', desc=data['intro'])


# The home cards share model numbers, filenames and feature lists with /products/.
# The introductions and technology copy below are specific to the homepage.
HOME = {
    'zh': {
        'title': 'CHONEX POWER | 崇瀚動能｜氫能發電、移動充電與重載無人機',
        'desc': '崇瀚動能以台灣 16 年精密製造為基礎，整合 PEMFC 與 SOFC，提供 5kW 可攜式發電、HC-5000 移動式氫能充電樁、6kW 重載無人機與 80kW～MW 級工業備援。',
        'heading': ('從地面到天空，讓氫能', '成為真正可用的力量。'),
        'intro': '我們不跟電網比一度電多少錢，我們解決的是「沒電可用的那一刻」。崇瀚動能以台灣 16 年精密製造為基礎，整合 PEMFC 與 SOFC 雙燃料電池技術、電力控制與儲供氫架構，提供從 5kW 可攜式發電、6kW 重載無人機，到 80kW～MW 級工業備援的完整氫能動力系統。',
        'buttons': ('探索四大主力產品 ↓', '預約技術詢價 ↗'),
        'select': '切換主視覺產品',
        'preview': (('CHONEX FC-6000', '（6kW 八軸重載氫能無人機）'), ('H2-5000', '（5kW 可攜式氫能發電機）'),
                    ('HC-5000', '（5kW 移動式氫能充電樁）'), ('H2-80K', '（80kW～MW 級大型氫能發電機組）')),
        'productsIntro': '當停電損失遠高於電費、電網擴容緩不濟急，或場域對噪音與零廢氣有嚴格要求時，氫能是值得優先評估的方案。',
        'largeIntro': '採模組化、即插即用架構設計，支援 PEMFC 與 SOFC 雙技術路線，專為 AI 資料中心與半導體備援、大型重型工地、冷鏈倉儲與災區微電網打造，為重視低噪音、無黑煙的場域提供柴油發電機組以外的備援電力選項。',
        'details': ('查看產品詳情 →','查看整合方案 →'),
        'servicesTitle': '專案租賃服務與關鍵動力零組件',
        'rental': ('氫能設備租賃服務', '依照活動檔期、施工工期與用電需求，提供短期、長期及專案型氫能發電機與 HC-5000 移動式氫能充電樁租賃服務，讓企業與展演主辦方輕鬆導入低噪音的潔淨電力。', '短期租賃 · 長期租賃 · 專案整合', '查看租賃方式 →'),
        'motor': ('無人機無刷馬達系列（5 款工業級動力選型）', '自主開發與精密製造五款高效率無刷馬達系列，已於日本京都展會進行實機運轉展示，支援多軸無人機、重載工業載具與 OEM／ODM 客製化動力整合。', '查看馬達規格 →'),
        'technologyIntro': '崇瀚動能不拘泥於單一發電硬體，而是整合 PEMFC、SOFC、複合式雙軌架構與氨裂解產氫技術，針對不同場域的燃料條件與負載曲線，提供最具經濟效益的氫能動力配置。',
        'technology': (
            ('低溫快速啟動、體積緊湊、使用時僅排出水、不直接排放 CO₂，對負載劇烈變化反應靈敏。', 'CHONEX FC-6000 無人機、H2-5000 可攜式發電機、HC-5000 5kW 移動式氫能充電樁、工地與災區應急電源。'),
            ('高發電效率且燃料彈性大（適用氫氣、天然氣、生質氣／沼氣），可結合餘熱回收實現熱電共生（CHP）或驅動製冷（CCHP 冷熱電三聯供）。', 'H2-80K～MW 級大型發電機組、醫院／飯店／食品廠熱電共生、AI 資料中心與冷鏈倉儲穩定基載。'),
            ('由 SOFC 負責 24 小時高效率穩定基載與餘熱回收，並由 PEMFC 承接瞬間湧現的尖峰負載與應急快速啟動，大幅提升系統動態反應速度與電堆壽命。', '負載劇烈波動的 AI 算力中心、半導體廠區微電網、大型工業園區不斷電核心。'),
            ('以容易常溫液化儲運的「氨（NH₃）」作為氫氣載體，透過現場氨裂解技術即產即用高純度氫氣，大幅降低長距離高壓氫氣鋼瓶運輸與儲存門檻；亦支援農畜牧沼氣轉化發電。', '港口與離島獨立微電網、大型加氫據點、工業園區集中供氫與長期固定式發電系統。')),
        'applications': '查看 12 大實戰產業應用場景 →',
        'made': 'MADE IN TAIWAN · 16 年精密製造經驗',
        'manufacturing': '源自半導體級精密製造的系統可靠度',
        'experience': '母公司「上元先進股份有限公司（原世構科技）」在台南累積 16 年 CNC 精密加工、鈑金焊接、波紋管、真空氣密零組件與設備半成品代組裝經驗。崇瀚動能以此為堅實後盾，從高氣密供氫管路、結構散熱到電力控制系統，全程在台灣完成研發、精密加工與實機整合測試。',
        'about': '認識崇瀚動能與品牌理念 →', 'parent': '前往上元先進官網 ↗',
        'contact': '不確定您的場域適合 5kW、80kW 還是 MW 級系統？',
        'consult': '請提供使用地點、負載需求、使用期間或感興趣的機型，由崇瀚動能工程團隊為您免費評估最適合的 PEMFC、SOFC 或複合式氫能動力配置。',
        'footer': ('CHONEX FC-6000 氫能無人機', 'H2-5000 可攜式氫能發電機', 'HC-5000 5kW 移動式氫能充電樁', 'H2-80K 大型氫能發電機組', '氫能設備租賃服務', '無人機無刷馬達系列'),
    },
    'en': {
        'title': 'Hydrogen Power, Mobile Charging & Heavy-Lift UAVs | CHONEX POWER | 崇瀚動能',
        'desc': 'CHONEX POWER integrates PEMFC and SOFC technology in Taiwan, from 5kW portable power and HC-5000 mobile charging to 6kW UAVs and 80kW to MW-scale industrial backup.',
        'heading': ('Hydrogen power for the ground and the sky.',),
        'intro': 'We solve the problem of having no power when you need it most. Price per kilowatt-hour on the grid tells only part of the story. Drawing on 16 years of precision manufacturing in Taiwan, CHONEX integrates PEMFC and SOFC fuel cells, power controls and hydrogen storage and delivery. Our hydrogen power systems range from 5kW portable generators and 6kW heavy-lift UAVs to 80kW and megawatt-scale industrial backup.',
        'buttons': ('Explore all four systems ↓', 'Request a consultation ↗'),
        'select': 'Choose a system to preview',
        'preview': (('CHONEX FC-6000','6kW heavy-lift hydrogen octocopter'), ('H2-5000','5kW portable fuel cell generator'), ('HC-5000','5kW mobile hydrogen charging station'), ('H2-80K','80kW to MW-scale generation')),
        'productsIntro': 'Hydrogen makes sense when downtime costs far more than electricity, grid upgrades take too long, or a site needs quiet power with no exhaust emissions.',
        'largeIntro': 'This modular, plug-and-play system supports PEMFC and SOFC configurations for AI data centers, semiconductor backup, heavy construction, cold storage and disaster recovery microgrids. It offers a quiet, smoke-free backup option alongside conventional diesel generators.',
        'details': ('View product details →','Explore system integration →'),
        'servicesTitle': 'Equipment rental and propulsion components',
        'rental': ('Hydrogen equipment rental', 'Rent fuel cell generators and HC-5000 mobile chargers by event, construction schedule or power requirement. Short-term, long-term and project rentals make quiet, clean power accessible to companies and event organizers.', 'Short-term · Long-term · Project integration', 'Explore rental options →'),
        'motor': ('Five industrial brushless motors for UAVs', 'We develop and manufacture five high-efficiency brushless motors for multirotor UAVs, heavy-duty industrial vehicles and custom OEM/ODM systems. We demonstrated the motors in operation at an exhibition in Kyoto, Japan.', 'View motor specifications →'),
        'technologyIntro': 'CHONEX integrates PEMFC, SOFC, hybrid systems and ammonia cracking to match fuel availability and load profiles with a cost-effective hydrogen power system.',
        'applications': 'Explore 12 industry applications →',
        'made': 'MADE IN TAIWAN · 16 years of precision manufacturing',
        'manufacturing': 'System reliability starts with semiconductor-grade manufacturing',
        'experience': 'Our parent company, HiPrime Advanced, has 16 years of experience in Tainan in CNC machining, sheet metal welding, bellows, vacuum components and equipment subassembly. From leak-tight hydrogen piping and heat dissipation to power controls, we develop, manufacture, integrate and test our systems in Taiwan.',
        'about': 'About CHONEX POWER →', 'parent': 'Visit HiPrime Advanced ↗',
        'contact': 'Does your site need 5kW, 80kW or megawatt-scale power?',
        'consult': 'Tell us your location, load, operating period or preferred model. Our engineers will assess which PEMFC, SOFC or hybrid configuration fits your needs at no charge.',
        'footer': ('CHONEX FC-6000 hydrogen UAV', 'H2-5000 portable fuel cell generator', 'HC-5000 5kW mobile hydrogen charger', 'H2-80K industrial fuel cell system', 'Hydrogen equipment rental', 'Brushless UAV motors'),
    },
    'ja': {
        'title': '水素発電・移動式充電・重量物輸送ドローン｜CHONEX POWER | 崇瀚動能',
        'desc': '台湾での精密製造を基盤にPEMFCとSOFCを統合。5kW可搬型発電機や HC-5000 移動式水素充電ステーション、6kWドローンから80kW～MW級の産業用予備電源まで対応します。',
        'heading': ('地上から空へ。水素の力を、', '現場で活きる力に。'),
        'intro': '系統電力の単価では測れない、必要なときに電気が使えないという課題に応えます。台湾で16年培った精密製造技術を基に、PEMFCとSOFCの燃料電池、電力制御、水素の貯蔵・供給を統合。5kW可搬型発電機、6kW重量物輸送ドローンから80kW～MW級の産業用予備電源まで、水素動力システムを提供します。',
        'buttons': ('4つの主要製品を見る ↓', '技術相談を予約 ↗'),
        'select': '製品プレビューの切り替え',
        'preview': (('CHONEX FC-6000','6kW重量物対応の水素8ロータードローン'), ('H2-5000','5kW可搬型水素発電機'), ('HC-5000','5kW移動式水素充電ステーション'), ('H2-80K','80kW～MW級大型水素発電システム')),
        'productsIntro': '停電の損失が電気代を大幅に上回る場合、系統の増強が間に合わない場合、騒音や排気ガスが厳しく制限される現場で、水素の力が活きます。',
        'largeIntro': 'モジュール式のプラグアンドプレイ設計でPEMFCとSOFCの両方式に対応。AIデータセンター、半導体工場の予備電源、大型建設現場、低温倉庫、被災地のマイクログリッドで、騒音や黒煙を抑えた、ディーゼル発電機以外の予備電源の選択肢を提供します。',
        'details': ('製品の詳細を見る →', 'システム構成を見る →'),
        'servicesTitle': 'プロジェクト向けレンタルと主要動力部品',
        'rental': ('水素機器レンタルサービス', 'イベント日程、工期、電力需要に合わせ、水素発電機と HC-5000 移動式水素充電ステーションの短期・長期・案件別レンタルを提供。企業や主催者は静かでクリーンな電源を手軽に導入できます。', '短期 · 長期 · プロジェクト統合', 'レンタル方法を見る →'),
        'motor': ('ドローン用ブラシレスモーター（産業用5機種）', '自社開発・精密製造した高効率ブラシレスモーター5機種は京都の展示会で実機運転を披露。マルチコプターや重量物輸送機、OEM／ODMの個別動力システムに対応します。', 'モーター仕様を見る →'),
        'technologyIntro': 'PEMFC、SOFC、両方式を組み合わせたシステム、アンモニア分解による水素製造を統合。燃料の調達条件と負荷の変化に合わせて、経済性に優れた水素電源を提案します。',
        'applications': '12の産業用途を見る →',
        'made': 'MADE IN TAIWAN · 16年の精密製造経験',
        'manufacturing': '半導体分野の精密製造が支えるシステムの信頼性',
        'experience': '親会社の上元先進は台南で16年にわたり、CNC精密加工、板金溶接、ベローズ、真空気密部品、装置の部分組立を手掛けてきました。高気密の水素配管、放熱構造から電力制御まで、台湾で研究開発・精密加工・実機統合試験を行います。',
        'about': '崇瀚動能の理念と歩み →', 'parent': '上元先進の公式サイト ↗',
        'contact': '必要な電源は5kW、80kW、またはMW級ですか？',
        'consult': '使用場所、負荷、使用期間、ご関心のある機種をお知らせください。技術チームがPEMFC、SOFC、複合型の中から最適な水素電源構成を無料で検討します。',
        'footer': ('CHONEX FC-6000 水素ドローン', 'H2-5000 可搬型水素発電機', 'HC-5000 5kW 移動式水素充電ステーション', 'H2-80K 大型水素発電システム', '水素機器レンタル', 'ドローン用ブラシレスモーター'),
    },
}
for language, data in HOME.items():
    T[language]['pages']['home'].update(title=data['title'], desc=data['desc'])
