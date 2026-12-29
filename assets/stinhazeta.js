{
  // Банка «Німеччина» (навчання) для кнопки «Поповнити».
  const JAR = "https://send.monobank.ua/jar/2ByeQ9YJXH";
  // День, коли газета вийшла: з нього рахується номер випуску і черга статей.
  const START = new Date(2026, 11, 25);
  const LG = document.documentElement.lang;
  const BASE = "";
  // Черга статей дня. Нову ставити першою з hot:1 і оновити START.
  const L = (s, yt) => [["Читати статтю", `statti/${s}/`], ["Сторінка лекції", `lektsii/${s}/`], ["Запис", `https://youtu.be/${yt}`]];
  const T = s => [["Читати том", `tomy/${s}/`]];
  const Q = [
    {t:"Homo ludens по-дорослому", s:"Аліса, гра і сучасні полотна", q:"Тварини грали задовго до людей, і людина не вигадала гру, а знайшла її в собі.", m:16, a:L("homo-ludens","ZZL5GAxFBhE"), p:"rabbit", hot:1},
    {t:"Квадратні фігури", s:"Том I.1 · Квадрат стає прямокутником, а ромб фігурою кохання", q:"Здорове кохання не стоїть рівним — воно гойдається рівним.", m:16, a:T("tom-1n"), p:"romb"},
    {t:"Обидва боки", s:"Світла лекція про славу, самотність і спів далі", q:"Світло полягає в тому, щоб бачити обидва боки", m:11, a:L("obydva-boky","fJtKec2ukyk"), p:"both"},
    {t:"Пентагон", s:"Том II · Третій погляд у розмові двох", q:"Здоровий пентагон — не той, що добре тримає п'ять кутів рівновіддалено, а той, що прагне згорнутись назад у квадрат.", m:54, a:T("tom-2"), p:"penta"},
    {t:"Той, хто ділить", s:"Батько як вимушено демонічна фігура", q:"Батьківство тут не генетичне і не вікове, а функціональне.", m:17, a:L("toi-khto-dilyt","FmbRX2FGD6w"), p:"cell"},
    {t:"Загальні поняття", s:"Том III · Рівні свідомості, контейнування і Свідок", q:"Бачення — це здатність суб'єкта мати такий обрис раніше, ніж той обрис стане знанням.", m:44, a:T("tom-3"), p:"eye"},
    {t:"Сторож і той, кого люблять", s:"Контроль і авторство", q:"Сцена показує, де народилася думка, а не доводить, що вона правильна.", m:12, a:L("storozh-i-toi-koho-liubliat","LKMJxxqUghE"), p:"key"},
    {t:"Практичні засади", s:"Том IV · П'ять статей про δ у повсякденні", q:"Уважність, яка тримає, виглядає як норма, але по структурі вона ближча до патології: вона платить за нерухомість.", m:18, a:T("tom-4"), p:"he"},
    {t:"Поріг і шов", s:"Де мова відділяє, з'єднує і зшиває", q:"Прогалина не є діагнозом і не є соромом.", m:13, a:L("porig-i-shov","VjrsRtD-2pk"), p:"seam"},
    {t:"Інше", s:"Том V · Історія України в розрізі δ і карнавал Бахтіна", q:"Жива мова, яка ніколи не калькує, — мертва мова, мова без контакту.", m:14, a:T("tom-5"), p:"mask"},
    {t:"Психонейронна специфічність", s:"Назва для одного випадку", q:"Вона не доводить, що термін правильний. Це мають довести інші люди, інші сцени і другий кут.", m:8, a:L("psykhoneironna-spetsyfichnist","4ufLFWqDGgQ"), p:"two"},
    {t:"Етичний рекрутинг", s:"Декларація нормопсихолінгвістики", q:"Якщо стане вибирати між гонораром і людиною, дисципліна обирає людину", m:16, a:[["Читати декларацію","deklaratsii/etychnyi-rekrutynh/"]], p:"human"},
    {t:"Квадрат", s:"Том I · Живомертвий портрет мовлення і геометрія психіки", q:"Перший такт — це не «бачу прогалину»; це накладаю λ-кут на δ-потік і отримую читання.", m:49, a:T("tom-1"), p:"square"},
  ];
  // Інші мови: тексти t = [назва, підзаголовок, цитата] у тому самому порядку, що й у Q.
  const X = {
    en: {
      f: [
        "It's good that you exist.",
        "Slow counts too.",
        "Your attention time deserves the best.",
        "Tea helps. So do hugs.",
        "A mistake means you are learning.",
        "You can fall behind and still be doing great.",
        "The world is better when you get enough sleep.",
        "A gap can glow too.",
        "A small step is enough for today.",
        "Say a kind word to someone. You count as well.",
      ],
      no: "issue No. ", hot: "Hot story of the day", day: "Article of the day", time: m => `Attention time: ${m} min`,
      m: "January February March April May June July August September October November December",
      d: "Sunday Monday Tuesday Wednesday Thursday Friday Saturday",
      b: {"Читати статтю":"Read the article", "Сторінка лекції":"Lecture page", "Запис":"Recording (UA)", "Читати том":"Read the volume", "Читати декларацію":"Read the declaration"},
      t: [
        ["Homo Ludens, the Grown-Up Way", "Alice, Play and Contemporary Canvases", "Animals played long before humans, and the human did not invent play but found it within."],
        ["Square Figures", "Volume I.1 · The square becomes a rectangle, and the rhombus the figure of love", "Healthy love does not stand even — it swings evenly."],
        ["Both Sides", "A Light Lecture on Fame, Loneliness and Singing On", "Light means seeing both sides"],
        ["Pentagon", "Volume II · The third gaze in a conversation of two", "A healthy pentagon is not one that holds its five angles well and equidistantly, but one that strives to fold back into a square."],
        ["The One Who Divides", "The Father as a Demonic Figure by Necessity", "Fatherhood here is neither genetic nor a matter of age; it is functional."],
        ["General Concepts", "Volume III · Levels of consciousness, containment and the Witness", "Vision is the subject's capacity to have such an outline before that outline becomes knowledge."],
        ["The Guardian and the One Who Is Loved", "Control and Authorship", "The scene shows where the thought was born; it does not prove that the thought is right."],
        ["Practical Principles", "Volume IV · Five articles on δ in everyday life", "An attentiveness that holds looks like the norm, but structurally it is closer to pathology: it pays for immobility."],
        ["Threshold and Seam", "Where Language Separates, Connects and Sews", "The gap is not a diagnosis and not a shame."],
        ["Other", "Volume V · The history of Ukraine through the lens of δ, and Bakhtin's carnival", "A living language that never calques is a dead language, a language without contact."],
        ["Psychoneural Specificity", "A Name for a Single Case", "It does not prove that the term is right. That has to be proved by other people, other scenes and the second angle."],
        ["Ethical Recruiting", "A Declaration of Normopsycholinguistics", "If it comes to a choice between the fee and the person, the discipline chooses the person"],
        ["The Square", "Volume I · A living-dead portrait of speech and the geometry of the psyche", "The first beat is not “I see a gap”; it is: I lay the λ-angle over the δ-stream and obtain a reading."],
      ],
    },
  }[LG];
  // Аплікації: прості форми з кольорового паперу, 600×250.
  const K="#17202e",R="#e4322b",B="#2f55e0",Y="#ffd23f",P="#ff9cc4",W="#fff",G="#8fce3a";
  const c=(x,y,r,f,e="")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`, d=(p,f,e="")=>`<path d="${p}" fill="${f}" ${e}/>`;
  const line=(p,s,w,e="")=>d(p,"none",`stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}`);
  const A = {
    rabbit:[B, d("M0 205Q300 165 600 205V250H0z",G)+`<ellipse cx="225" cy="216" rx="150" ry="25" fill="${K}"/>`
      +d("M176 120C140 60 150 12 172 14c22 2 26 56 24 100zM228 114C226 56 250 8 272 18c20 10 0 68-20 104z",W)+d("M178 104C158 64 160 32 171 32c10 2 14 38 14 70zM238 104c2-36 16-68 26-64 9 6-2 38-14 66z",P)
      +d("M140 216c-6-60 22-106 74-106s80 46 74 106q-74 22-148 0z",W)+c(190,154,8,K)+c(238,154,8,K)+d("M206 174h16l-8 10z",R)+line("M214 184v8M160 176l-38-8M160 186l-38 6M268 176l38-8M268 186l38 6",K,3)
      +line("M286 200Q350 230 402 150",Y,5)+`<g transform="rotate(10 440 118)"><rect x="428" y="44" width="24" height="18" rx="5" fill="${R}"/>`+c(440,118,60,Y)+c(440,118,47,W)+line("M440 118V84M440 118l24 14",K,7)+c(440,118,6,R)+line("M440 76v6M440 154v6M398 118h6M476 118h6",K,4)+`</g>`+`<g transform="rotate(-14 545 70)"><rect x="522" y="38" width="48" height="66" rx="5" fill="${W}"/>`+d("M546 86c-30-22-16-36 0-22 16-14 30 0 0 22z",R)+`</g>`],
    romb:[P, d("M300 14 500 125 300 236 100 125z",R)+line("M300 125C250 40 160 60 160 125s90 85 140 0 140-65 140 0-90 85-140 0z",W,16)+c(300,125,15,Y)],
    both:[B, `<rect x="300" width="300" height="250" fill="${Y}"/>`+d("M300 45a80 80 0 0 0 0 160z",W)+d("M300 45a80 80 0 0 1 0 160z",R)+line("M410 125h50M390 65l38-32M390 185l38 32",R,12)+c(120,60,6,W)+c(180,190,5,W)+c(70,150,7,W)+c(200,80,4,W)],
    penta:[Y, d("M300 18 422 107 375 235H225L178 107z",B)+`<rect x="248" y="90" width="104" height="104" fill="${W}"/>`+c(300,18,15,R)+c(422,107,11,K)+c(375,235,11,K)+c(225,235,11,K)+c(178,107,11,K)],
    cell:[R, c(230,125,92,P)+c(370,125,92,Y)+c(230,125,34,K)+c(370,125,34,B)+line("M300 6V244",W,8,'stroke-dasharray="18 18"')],
    eye:[G, d("M90 125Q300-50 510 125 300 300 90 125z",W)+c(300,125,74,B)+c(300,125,36,K)+c(324,100,14,W)],
    key:[K, `<rect x="330" y="20" width="150" height="230" fill="${R}"/><rect x="350" y="40" width="110" height="80" fill="#b81f1a"/>`+c(446,150,11,Y)+c(150,125,50,Y)+c(150,125,22,K)+d("M195 113h130v24h-20v26h-22v-26h-20v18h-20v-18h-48z",Y)],
    he:[P, d("M210 30h190v62H282v138h-72z",K)+line("M430 80q30 30 0 60M462 60q50 50 0 100M494 40q70 70 0 140",R,11)],
    seam:[W, `<rect width="292" height="250" fill="${B}"/><rect x="308" width="292" height="250" fill="${R}"/>`+line("M262 30l76 26M262 74l76 26M262 118l76 26M262 162l76 26M262 206l76 26",Y,11)],
    mask:[Y, d("M170 40Q300 0 430 40 450 190 300 232 150 190 170 40z",R)+d("M300 20Q370 16 430 40 450 190 300 232z",W)+c(246,104,20,K)+c(354,104,20,K)+line("M236 158Q300 214 364 158",K,12)+d("M110 60l50 14-40 30zM490 60l-50 14 40 30z",B)],
    two:[G, c(245,125,96,B)+c(355,125,96,Y)+d("M300 46a96 96 0 0 1 0 158 96 96 0 0 1 0-158z",W)+line("M300 88v74",R,12)],
    human:[B, c(300,76,48,Y)+d("M196 250c0-84 44-116 104-116s104 32 104 116z",R)+d("M300 214c-46-32-24-58 0-34 24-24 46 2 0 34z",W)],
    square:[R, `<rect x="205" y="30" width="190" height="190" fill="${W}"/>`+line("M205 125h190M300 30v190",K,5)+c(300,125,20,Y)+c(205,30,12,K)+c(395,30,12,K)+c(205,220,12,K)+c(395,220,12,K)],
  };
  const M=X ? X.m.split(" ") : "січня лютого березня квітня травня червня липня серпня вересня жовтня листопада грудня".split(" ");
  const D=X ? X.d.split(" ") : "неділя понеділок вівторок середа четвер п'ятниця субота".split(" ");
  const $ = i => document.getElementById(i), url = u => /^http/.test(u) ? u : BASE + u;
  const midnight = x => new Date(x.getFullYear(), x.getMonth(), x.getDate());
  const days = (a, b) => Math.round((b - a) / 864e5);
  let off = 0, shown;
  function draw() {
    const t = midnight(new Date()); t.setDate(t.getDate() + off);
    const n = days(START, t), i = ((n % Q.length) + Q.length) % Q.length, a = Q[i], [t1, s1, q1] = X ? X.t[i] : [a.t, a.s, a.q];
    shown = midnight(new Date()).getTime();
    $("sgM").textContent = M[t.getMonth()] + " " + t.getFullYear();
    $("sgD").textContent = t.getDate(); $("sgW").textContent = D[t.getDay()];
    $("sgLeaf").classList.toggle("we", t.getDay() % 6 === 0);
    $("sgNo").textContent = n >= 0 ? (X ? X.no : "випуск № ") + (n + 1) : "";
    $("sgStamp").textContent = a.hot && n < Q.length ? (X ? X.hot : "Гаряча стаття дня") : X ? X.day : "Стаття дня";
    $("sgTitle").textContent = t1; $("sgSub").textContent = s1; $("sgQuote").textContent = q1;
    $("sgTime").textContent = X ? X.time(a.m) : "Увагочас: " + a.m + " хв";
    const [bg, art] = A[a.p];
    $("sgPic").innerHTML = `<svg viewBox="0 0 600 250" aria-hidden="true"><rect width="600" height="250" fill="${bg}"/>${art}</svg>`;
    $("sgAct").innerHTML = a.a.map(([x, u], i) => `<a class="sgb${i ? " o" : ""}" href="${url(u)}">${X ? X.b[x] : x}</a>`).join("");
    $("sgPrev").disabled = n <= 0; $("sgPrev").style.opacity = n <= 0 ? .3 : 1;
  }
  // Жовтий папірець: щоразу інша добра фраза.
  const F = X ? X.f : [
    "Добре, що ти є.",
    "Повільно теж рахується.",
    "Твій увагочас вартий найкращого.",
    "Чай допомагає. Обійми теж.",
    "Помилка означає, що ти вчишся.",
    "Можна не встигати й усе одно бути молодцем.",
    "Світ кращий, коли ти висипаєшся.",
    "Прогалина теж уміє світитися.",
    "Сьогодні вистачить і маленького кроку.",
    "Скажи комусь добре слово. Можна собі.",
  ];
  $("sgFraza").textContent = F[Math.floor(Math.random() * F.length)];
  $("sgPrev").onclick = () => { off--; draw(); };
  $("sgNext").onclick = () => { off++; draw(); };
  $("sgNow").onclick = () => { off = 0; draw(); };
  document.querySelectorAll("[data-jar]").forEach(b => { if (JAR) b.href = JAR; });
  // Опівночі листок перегортається сам, навіть якщо сторінка відкрита.
  const tick = () => { if (midnight(new Date()).getTime() !== shown) { off = 0; draw(); } };
  setInterval(tick, 60000); document.addEventListener("visibilitychange", tick);
  draw();
}
