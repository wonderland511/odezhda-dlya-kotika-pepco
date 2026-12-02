# Генератор index.html: одежда для котика из Pepco Сербия, размер M.
# Стили и скрипты берутся из шаблона страницы WB (../odezhda-dlya-kotika/template.html).
# Данные со страниц pepco.rs 02.12.2026. Курс: средний курс НБС на 02.12.2026 (курсовая листа № 230).
import html, re

RATE = 108.3134  # RSD за 1 $
E = html.escape

def usd(rsd):
    return f"${rsd / RATE:.2f}".replace(".", ",")

def rsd(x):
    return f"{x:,}".replace(",", " ") + " RSD"

ITEMS = [
 dict(k="duks", plu=639355, n=3, badge=("🦌 Как шапочка на фото", "best"),
      url="https://pepco.rs/products/praznicni-duks-za-kucne-ljubimce-639355?Colour=Multicolor&Size=M",
      name="Праздничная толстовка с оленьими рожками", sr="Praznični duks za kućne ljubimce",
      price=650, sizes="S, M, L", color="красный с белой опушкой",
      desc="Толстовка с капюшоном и оленьими рожками. Мягкий материал, вышитый олень на спине, отверстия для лап, крой не сковывает движений.",
      feats=["Капюшон с рожками, как шапочка на фото котика", "Мягкая, с белой опушкой", "Отверстия для лап"],
      alts=["Красная толстовка с рожками, вид со спины", "Щенок в толстовке с рожками у ёлки", "Толстовка с рожками, вид снизу"]),
 dict(k="pom", plu=639410, n=2, badge=None,
      url="https://pepco.rs/products/crveni-dzemper-sa-ukrasnim-pomponima-639410?Colour=Multicolor&Size=M",
      name="Красный свитер с помпонами", sr="Crveni džemper sa ukrasnim pomponima",
      price=600, sizes="S, M, L, XL", color="ярко-красный, зелёные и белые помпоны",
      desc="Вязаный свитер ярко-красного цвета с контрастными помпонами. Высокий ворот согревает в холодные дни, крой помогает свитеру хорошо сесть.",
      feats=["Высокий ворот", "Праздничные помпоны", "Единственный с размером XL"],
      alts=["Красный свитер с помпонами, вид со спины", "Красный свитер, вид снизу"]),
 dict(k="romb", plu=639408, n=2, badge=None,
      url="https://pepco.rs/products/dzemper-za-ljubimce-sa-rombovima-639408?Colour=Multicolor&Size=M",
      name="Свитер с ромбами", sr="Džemper za ljubimce sa rombovima",
      price=600, sizes="S, M, L", color="бежевый, ромбы коричневые и серые",
      desc="Вязаный свитер с высоким воротом и классическим узором из ромбов на бежевом фоне.",
      feats=["Высокий ворот", "Спокойный классический узор", "Подойдёт не только к праздникам"],
      alts=["Бежевый свитер с ромбами, вид со спины", "Свитер с ромбами, вид снизу"]),
 dict(k="knit", plu=635601, n=2, badge=None,
      url="https://pepco.rs/products/dzemper-za-psa-sa-pletenim-uzorkom-s-l-635601?Colour=Multicolor&Size=M",
      name="Вязаный свитер с узором «косы»", sr="Džemper za psa sa pletenim uzorkom S-L",
      price=600, sizes="S, M, L", color="коричневый, однотонный",
      desc="Вязаный однотонный свитер с узором и высоким воротом. В названии написано «для собаки». На фото это такой же вязаный свитер с высоким воротом, как остальные.",
      feats=["Высокий ворот", "Однотонный, сочетается с чем угодно", "Объёмная вязка"],
      alts=["Коричневый вязаный свитер с косами, вид со спины", "Коричневый свитер, вид снизу"]),
 dict(k="hat", plu=639358, n=2, badge=("Самая дешёвая", "price"),
      url="https://pepco.rs/products/kapa-deda-mraza-za-ljubimce-639358",
      name="Шапка Деда Мороза", sr="Kapa Deda Mraza za ljubimce",
      price=250, sizes="S, M, L", color="красная с белой опушкой",
      desc="Шапка Деда Мороза с мягкой белой опушкой, пушистым помпоном и регулируемой застёжкой под шеей. Pepco пишет, что она для праздничных фото и семейных праздников.",
      feats=["Застёжка под шеей регулируется", "Пушистый помпон", "Для новогодних фото"],
      alts=["Красная шапка Деда Мороза для питомца", "Застёжка шапки со стопором крупным планом"]),
]

def card(it, i):
    k = it["k"]
    slides = "".join(
        f'<button type="button"><img src="img/{k}-{j}.jpg" alt="{E(a)}" loading="{"eager" if i < 2 and j == 1 else "lazy"}" onerror="this.closest(\'button\').remove()"></button>'
        for j, a in enumerate(it["alts"][: it["n"]], 1))
    badges = '<span class="badge v-ok">✓ Размер M</span>'
    if it["badge"]:
        badges += f'<span class="badge {it["badge"][1]}">{E(it["badge"][0])}</span>'
    feats = "".join(f"<li>{E(x)}</li>" for x in it["feats"])
    return f'''
<article class="card product reveal d{(i % 3) + 1}" id="{k}">
  <div class="carousel">
    <div class="track">{slides}</div>
    <span class="zoomhint">Нажмите, чтобы увеличить</span>
    <button class="cbtn prev" type="button" aria-label="Предыдущее фото">‹</button>
    <button class="cbtn next" type="button" aria-label="Следующее фото">›</button>
    <div class="dots"></div>
  </div>
  <div class="body">
    <div class="rank">{badges}</div>
    <h3>{E(it["name"])}</h3>
    <p class="srname">{E(it["sr"])}</p>
    <div class="price"><span class="usd">{usd(it["price"])}</span><span class="rub">{rsd(it["price"])}</span></div>
    <div class="sizebox"><span class="lbl">Размер для котика</span><span class="sz">M</span><span class="dims">В продаже: {E(it["sizes"])}</span></div>
    <p class="why">{E(it["desc"])}</p>
    <ul class="facts">
      <li><span class="k">Цвет</span><span>{E(it["color"])}</span></li>
      <li><span class="k">Артикул (PLU)</span><span>{it["plu"]}</span></li>
    </ul>
    <div class="pc"><div class="plus"><b>Особенности</b><ul>{feats}</ul></div></div>
    <a class="btn" href="{E(it["url"])}" target="_blank" rel="noopener">Открыть на pepco.rs →</a>
  </div>
</article>'''

def table():
    rows = "".join(
        f'<tr><td><a href="#{it["k"]}">{E(it["name"])}</a><span class="sub">{E(it["sr"])}</span></td><td><b>M</b></td>'
        f'<td>{E(it["sizes"])}</td><td>{usd(it["price"])}<span class="sub">{rsd(it["price"])}</span></td>'
        f'<td><a href="{E(it["url"])}" target="_blank" rel="noopener">{it["plu"]}</a></td></tr>' for it in ITEMS)
    total = sum(it["price"] for it in ITEMS)
    rows += f'<tr class="total"><td><b>Всё вместе</b></td><td></td><td></td><td><b>{usd(total)}</b><span class="sub">{rsd(total)}</span></td><td></td></tr>'
    return rows

BODY = '''<body>

<header class="hero">
  <div class="wrap herogrid">
    <div>
      <p class="eyebrow reveal">Подборка · Pepco Сербия</p>
      <h1 class="reveal d1">Одежда для котика</h1>
      <ul class="chips reveal d3">
        <li>Шея <b>25 см</b></li>
        <li>Грудь <b>33 см</b></li>
        <li>Спинка <b>33 см</b></li>
        <li>Размер <b>M</b></li>
        <li>Вещей: <b>{{N}}</b></li>
      </ul>
    </div>
    <figure class="mycat reveal d2">
      <img src="img/my-cat.jpg" alt="Котик в красной шапочке с оленьими рожками" data-lb>
      <figcaption>Для кого подборка</figcaption>
    </figure>
  </div>
</header>

<main>
<section>
  <div class="wrap">
    <div class="card verdict reveal">
      <div>
        <span class="badge best">Важно: только в магазинах</span>
        <h2 style="margin-top:12px">На pepco.rs нельзя купить онлайн</h2>
        <p>На страницах товаров нет корзины, есть только кнопка <strong>«Pronađi prodavnicu»</strong> (найти магазин). Pepco пишет, что на сайте показан <strong>ассортимент, который постепенно появится в магазинах</strong>. Цены, количество и наличие в конкретном магазине могут отличаться. Перед поездкой проверьте, есть ли размер M в ближайшем магазине.</p>
      </div>
      <a class="btn" href="{{FIRST_URL}}" target="_blank" rel="noopener">Открыть pepco.rs →</a>
    </div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <h2 class="reveal">Про размер M</h2>
    <div class="how">
      <div class="card reveal d1">
        <span class="num">1</span>
        <h3>Размер выбрали вы</h3>
        <p>Для этих пяти вещей Pepco не публикует таблицу размеров, указаны только буквы S, M, L (у красного свитера ещё XL). Поэтому везде стоит размер M, как вы сказали.</p>
      </div>
      <div class="card reveal d2">
        <span class="num">2</span>
        <h3>Подсказка от Pepco</h3>
        <p>У другой одежды для питомцев в Pepco Сербия, толстовки с грибами, мерки есть: у M длина спины 35 см (S — 25, L — 45). Спинка котика 33 см, это ближе всего к M. Для свитеров из подборки это только ориентир.</p>
      </div>
      <div class="card reveal d3">
        <span class="num">3</span>
        <h3>Можно вернуть</h3>
        <p>Pepco даёт 30 дней на возврат во всех магазинах. Если M не сядет, вещь можно вернуть. Сохраните чек.</p>
      </div>
    </div>
  </div>
</section>

<section id="items">
  <div class="wrap">
    <h2 class="reveal">Размер M <span class="count">{{N}}</span></h2>
    <div class="grid2">{{CARDS}}</div>
  </div>
</section>

<section id="compare">
  <div class="wrap">
    <div class="tablehead">
      <h2 class="reveal">Все {{N}} вещей в одной таблице</h2>
      <img class="sticker" src="img/sticker.jpg" alt="Милый серый котик в розовом свитере с узором" title="Фото: Ngase, CC BY 4.0, Wikimedia Commons">
    </div>
    <div class="tablewrap reveal d1">
      <table>
        <thead><tr><th>Вещь</th><th>Ваш размер</th><th>Размеры в продаже</th><th>Цена</th><th>Артикул</th></tr></thead>
        <tbody>{{TABLE}}</tbody>
      </table>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <p>Курс: 1 $ = {{RATE}} RSD, средний курс Национального банка Сербии на 02.12.2026 (курсовая листа № 230). Взят из <a href="https://kurs.resenje.org/api/v1/currencies/usd/rates/2026-12-02" target="_blank" rel="noopener">kurs.resenje.org</a>, сверить можно на <a href="https://www.nbs.rs/" target="_blank" rel="noopener">nbs.rs</a>.</p>
    <p>Цены, размеры и фото взяты со страниц pepco.rs 2 декабря 2026 года.</p>
  </div>
</footer>

'''

tpl = open("../odezhda-dlya-kotika/template.html", encoding="utf-8").read()
head = tpl[: tpl.index("<body>")]
tail = tpl[tpl.index('<div class="lb"'):]
head = head.replace("<title>Одежда для котика по меркам</title>", "<title>Одежда для котика: Pepco Сербия</title>")
head = head.replace("</style>", ".srname{margin:-6px 0 0;color:var(--muted);font-size:14px;font-style:italic}\n.pc{grid-template-columns:1fr}\ntr.total td{background:var(--bg2)}\n</style>")
page = head + BODY + tail
cards = "".join(card(it, i) for i, it in enumerate(ITEMS))
page = (page.replace("{{CARDS}}", cards).replace("{{TABLE}}", table())
            .replace("{{N}}", str(len(ITEMS))).replace("{{FIRST_URL}}", "https://pepco.rs/")
            .replace("{{RATE}}", f"{RATE:.4f}".replace(".", ",")))
assert "{{" not in page
open("index.html", "w", encoding="utf-8").write(page)
print("ok", len(page))
