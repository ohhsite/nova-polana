import { useEffect, useRef, useState } from "react";
import { site, services, faq } from "./site.config";

export function Arrow() {
  return <span aria-hidden="true">↗</span>;
}
function Photo({
  name,
  alt,
  className = "",
  eager = false,
}: {
  name: string;
  alt: string;
  className?: string;
  eager?: boolean;
}) {
  return (
    <img
      className={className}
      src={`/images/${name}-1280.webp`}
      srcSet={`/images/${name}-640.webp 640w, /images/${name}-1280.webp 1280w, /images/${name}-1920.webp 1920w`}
      sizes="(max-width: 700px) 100vw, 60vw"
      alt={alt}
      loading={eager ? "eager" : "lazy"}
      fetchPriority={eager ? "high" : undefined}
      decoding="async"
    />
  );
}
const scenes = [
  {
    name: "wesele",
    label: "Eleganckie przyjęcie",
    caption: "Wesela i uroczystości rodzinne",
  },
  {
    name: "ogrod",
    label: "Spotkanie w plenerze",
    caption: "Integracja, grill i strefa relaksu",
  },
  {
    name: "party",
    label: "Wieczorna impreza",
    caption: "Urodziny i spotkania okolicznościowe",
  },
] as const;
const gallery = [
  ["wesele", "Namiot przygotowany na przyjęcie weselne"],
  ["ogrod", "Zielona przestrzeń, namioty i miejsce na ognisko"],
  ["party", "Namiot w kolorowej aranżacji imprezowej"],
  ["relaks", "Jacuzzi i sauna w strefie relaksu"],
  ["grill", "Strefa grillowa obok namiotu"],
  ["dzieci", "Dmuchane atrakcje dla dzieci"],
  ["wieczor", "Wieczorna impreza z oświetleniem pod namiotem"],
  ["plener", "Przestrzeń plenerowa Nova Polana w Białymstoku"],
];
export default function App({ path = "/" }: { path?: string }) {
  const is404 = path !== "/";
  useEffect(() => {
    if (
      typeof window === "undefined" ||
      window.matchMedia("(prefers-reduced-motion: reduce)").matches ||
      !("IntersectionObserver" in window)
    )
      return;
    const observer = new IntersectionObserver(
      (entries) =>
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        }),
      { threshold: 0.08 },
    );
    document
      .querySelectorAll(
        ".section-top, .intro-grid, .place-photo, .occasion-card, .experience-copy, .gallery-item, .steps > div",
      )
      .forEach((element) => {
        if (element.getBoundingClientRect().top > window.innerHeight) {
          element.classList.add("scroll-reveal");
          observer.observe(element);
        }
      });
    return () => {
      observer.disconnect();
      document
        .querySelectorAll(".scroll-reveal")
        .forEach((element) => element.classList.remove("scroll-reveal"));
    };
  }, []);
  const [scene, setScene] = useState(0);
  const currentScene = scenes[scene] ?? scenes[0];
  const [menu, setMenu] = useState(false),
    [active, setActive] = useState(0),
    [lightbox, setLightbox] = useState(false);
  const dialog = useRef<HTMLDialogElement>(null);
  const opener = useRef<HTMLButtonElement | null>(null);
  useEffect(() => {
    if (!lightbox) return;
    const node = dialog.current;
    if (node && !node.open) node.showModal();
    const before = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = before;
      if (node?.open) node.close();
    };
  }, [lightbox]);
  function closeGallery() {
    dialog.current?.close();
    setLightbox(false);
    opener.current?.focus();
  }
  const [kind, setKind] = useState("Wesele / poprawiny"),
    [date, setDate] = useState(""),
    [guests, setGuests] = useState("");
  const sms = `Dzień dobry! Interesuje mnie organizacja wydarzenia w Nova Polana. Rodzaj: ${kind}. Termin: ${date ? date.split("-").reverse().join(".") : "do ustalenia"}. Liczba gości: ${guests || "do ustalenia"}. Proszę o informację o dostępności i ofercie.`;
  const [smsReady, setSmsReady] = useState(false),
    [copied, setCopied] = useState(false);
  const currentPhoto = gallery[active] ?? gallery[0]!;
  const jump = "#";
  return (
    <>
      <a className="skip" href="#main">
        Przejdź do treści
      </a>
      <header className="header">
        <a className="brand" href="/" aria-label="Nova Polana — strona główna">
          <img src="/images/logo-320.webp" alt="" />
          <span>
            Nova Polana<small>GRILL & CHILL</small>
          </span>
        </a>
        <nav
          id="mobile-nav"
          className={menu ? "nav open" : "nav"}
          aria-label="Menu główne"
        >
          <a onClick={() => setMenu(false)} href={`${jump}miejsce`}>
            Poznaj miejsce
          </a>
          <a onClick={() => setMenu(false)} href={`${jump}okazje`}>
            Oferta
          </a>
          <a onClick={() => setMenu(false)} href={`${jump}galeria`}>
            Galeria
          </a>
          <a onClick={() => setMenu(false)} href="#kontakt">
            Kontakt
          </a>
        </nav>
        <a className="header-cta" href="tel:+48887788951">
          887 788 951 <Arrow />
        </a>
        <button
          className="menu-toggle"
          aria-expanded={menu}
          aria-controls="mobile-nav"
          aria-label={menu ? "Zamknij menu" : "Otwórz menu"}
          onClick={() => setMenu(!menu)}
        >
          {menu ? "✕" : "☰"}
        </button>
      </header>
      <main id="main">
        {is404 ? (
          <section className="section not-found">
            <p className="eyebrow">404 / zgubiony szlak</p>
            <h1>Wróćmy na polanę.</h1>
            <a className="button" href="/">
              Strona główna <Arrow />
            </a>
          </section>
        ) : (
          <>
            <section className="hero">
              <div className="hero-copy">
                <p className="eyebrow">
                  <span className="dot" /> BIAŁYSTOK · KOPERNIKA 58 C
                </p>
                <h1 className="hero-title">
                  Kompleksowa organizacja <em>imprez okolicznościowych</em>{" "}
                  <span>w Białymstoku</span>
                </h1>
                <p className="hero-lead">
                  Wesela, poprawiny, urodziny i wydarzenia firmowe — w plenerze
                  i pod namiotem. Zajmujemy się organizacją na miejscu: od
                  aranżacji przestrzeni, przez catering i obsługę, po atrakcje
                  dla gości.
                </p>
                <div className="hero-actions">
                  <a className="button" href="#kontakt">
                    Zaplanuj wydarzenie <Arrow />
                  </a>
                  <a className="text-link" href="#miejsce">
                    Rozejrzyj się <span aria-hidden="true">↓</span>
                  </a>
                </div>
                <div className="hero-note">
                  <span className="tiny-sun">✳</span> Miejsce, catering i
                  atrakcje.
                  <br />
                  Organizacja w jednym miejscu.
                </div>
              </div>
              <div className="hero-visual">
                <Photo
                  key={currentScene.name}
                  name={currentScene.name}
                  alt={currentScene.caption + " — Nova Polana w Białymstoku"}
                  eager
                />
                <a
                  className="hero-logo"
                  href="#miejsce"
                  aria-label="Poznaj Nova Polana Grill & Chill"
                >
                  <img
                    src="/images/logo-320.webp"
                    width="320"
                    height="320"
                    alt="Nova Polana Grill & Chill"
                  />
                </a>
                <div className="scene-picker">
                  <p id="scene-label">
                    Jedno miejsce. Wybierz charakter wydarzenia.
                  </p>
                  <div
                    className="scene-options"
                    role="group"
                    aria-labelledby="scene-label"
                  >
                    {scenes.map((item, i) => (
                      <button
                        key={item.name}
                        type="button"
                        aria-pressed={scene === i}
                        onClick={() => setScene(i)}
                      >
                        {item.label}
                        <span aria-hidden="true">↗</span>
                      </button>
                    ))}
                  </div>
                  <p className="scene-caption" aria-live="polite">
                    {currentScene.caption}
                  </p>
                </div>
              </div>
              <div className="hero-bottom">
                <span>KOMPLEKSOWA ORGANIZACJA.</span>
                <span>CATERING I OBSŁUGA.</span>
                <span>ATRAKCJE NA MIEJSCU.</span>
              </div>
            </section>
            <section id="miejsce" className="section introduction">
              <div className="section-top">
                <p className="eyebrow">NOVA POLANA GRILL & CHILL</p>
                <span className="section-no">01 / MIEJSCE</span>
              </div>
              <div className="intro-grid">
                <h2>
                  Kompletna przestrzeń.
                  <br />
                  <em>Profesjonalna organizacja.</em>
                </h2>
                <div>
                  <p className="large-copy">
                    Twoje wydarzenie od początku do końca — w jednym miejscu.
                  </p>
                  <p>
                    Nova Polana Grill & Chill przy ul. Kopernika 58 C w
                    Białymstoku łączy teren plenerowy, namioty imprezowe i
                    strefy wypoczynku. Organizujemy przyjęcia na miejscu,
                    koordynując przygotowanie przestrzeni, catering, obsługę
                    gastronomiczną i uzgodnione atrakcje. Zakres realizacji
                    dopasowujemy do rodzaju wydarzenia, liczby gości i budżetu.
                  </p>
                </div>
              </div>
              <div className="place-photo">
                <Photo
                  name="ogrod"
                  alt="Teren Nova Polana — trawnik, namioty i strefy wypoczynku"
                />
                <span className="photo-caption">
                  Przestrzeń na wydarzenia.
                  <br />
                  <em>Organizacja dopasowana do Ciebie.</em>
                </span>
                <a
                  href={site.maps}
                  target="_blank"
                  rel="noreferrer"
                  className="location-pill"
                >
                  Białystok, Kopernika 58 C <Arrow />
                </a>
              </div>
            </section>
            <section id="okazje" className="section occasions">
              <div className="section-top">
                <p className="eyebrow">
                  OFERTA DLA KLIENTÓW INDYWIDUALNYCH I FIRM
                </p>
                <span className="section-no">02 / TWOJE WYDARZENIE</span>
              </div>
              <div className="section-heading">
                <h2>
                  Organizacja przyjęć
                  <br />
                  <em>i wydarzeń firmowych.</em>
                </h2>
                <p>
                  Przygotowujemy wydarzenia na miejscu, z indywidualnie dobranym
                  menu, aranżacją i atrakcjami.
                </p>
              </div>
              <div className="occasion-grid">
                {services.map((s, i) => (
                  <a
                    className="occasion-card"
                    href="#kontakt"
                    onClick={() => {
                      setKind(
                        s.title === "Wesela i poprawiny"
                          ? "Wesele / poprawiny"
                          : s.title === "Imprezy firmowe"
                            ? "Impreza firmowa"
                            : "Urodziny i przyjęcia",
                      );
                      setSmsReady(false);
                      setCopied(false);
                    }}
                    key={s.slug}
                  >
                    <div className="card-image">
                      <Photo name={s.image} alt={s.title + " w Nova Polana"} />
                      <span className="card-number">0{i + 1}</span>
                      <span className="circle-arrow">
                        <Arrow />
                      </span>
                    </div>
                    <h3>{s.title}</h3>
                    <p>{s.short}</p>
                    <span className="card-link">
                      Zaplanuj to wydarzenie <Arrow />
                    </span>
                  </a>
                ))}
              </div>
              <div className="occasion-foot">
                <span>
                  Masz inny powód do świętowania? Ognisko ze znajomymi,
                  imieniny, spotkanie rodzinne?
                </span>
                <a className="text-link" href="#kontakt">
                  Omówmy zakres organizacji <Arrow />
                </a>
              </div>
            </section>

            <section className="experience section">
              <div className="experience-visual">
                <Photo
                  name="relaks"
                  alt="Strefa jacuzzi i drewniana sauna na Nova Polana"
                />
                <span className="experience-stamp">
                  MNIEJ POŚPIECHU.
                  <br />
                  WIĘCEJ CHILLU.
                </span>
              </div>
              <div className="experience-copy">
                <p className="eyebrow">INFRASTRUKTURA I ATRAKCJE</p>
                <h2>
                  Więcej możliwości
                  <br />
                  <em>dla Twoich gości.</em>
                </h2>
                <p>
                  Rozmowy przy grillu, relaks w jacuzzi, wspólny wieczór przy
                  ognisku. Tutaj każdy może znaleźć swój sposób na dobry czas.
                </p>
                <div className="amenity-list">
                  {[
                    [
                      "01",
                      "Grill & ognisko",
                      "Smak spotkań na świeżym powietrzu.",
                    ],
                    [
                      "02",
                      "Jacuzzi & sauna",
                      "Strefa relaksu jako uzupełnienie wydarzenia.",
                    ],
                    [
                      "03",
                      "Atrakcje dla dzieci",
                      "Dmuchane atrakcje i przestrzeń do zabawy.",
                    ],
                    [
                      "04",
                      "Namioty & strefy relaksu",
                      "Przestrzeń na przyjęcie i odpoczynek.",
                    ],
                  ].map(([n, t, d]) => (
                    <div key={n}>
                      <span>{n}</span>
                      <div>
                        <h3>{t}</h3>
                        <p>{d}</p>
                      </div>
                      <span aria-hidden="true">↗</span>
                    </div>
                  ))}
                </div>
                <p className="small-note">
                  Zakres i dostępność atrakcji uzgadniamy indywidualnie przy
                  przygotowaniu oferty.
                </p>
              </div>
            </section>
            <section id="galeria" className="section gallery-section">
              <div className="section-top">
                <p className="eyebrow">PRAWDZIWE MIEJSCE. PRAWDZIWE CHWILE.</p>
                <span className="section-no">03 / GALERIA</span>
              </div>
              <div className="section-heading">
                <h2>
                  Zobacz jak może wyglądać
                  <br />
                  <em>Twoje wydarzenie.</em>
                </h2>
                <p>
                  Jedno miejsce, wiele możliwości.
                  <br />
                  Kliknij zdjęcie, żeby zobaczyć więcej.
                </p>
              </div>
              <div className="gallery-grid">
                {gallery.map(([name, alt], i) => (
                  <button
                    key={name}
                    className={`gallery-item gallery-${i}`}
                    onClick={(e) => {
                      opener.current = e.currentTarget;
                      setActive(i);
                      setLightbox(true);
                    }}
                    aria-label={`Powiększ zdjęcie: ${alt}`}
                  >
                    <Photo name={name} alt={alt} />
                    <span>
                      {i === 0
                        ? "Przyjęcia z klimatem"
                        : i === 1
                          ? "Swoboda w plenerze"
                          : i === 2
                            ? "Wieczory po swojemu"
                            : alt}
                      <Arrow />
                    </span>
                  </button>
                ))}
              </div>
            </section>
            <section className="process section">
              <div>
                <p className="eyebrow">ORGANIZACJA KROK PO KROKU</p>
                <h2>
                  Od zapytania
                  <br />
                  <em>do gotowego wydarzenia.</em>
                </h2>
                <a className="button button-light" href="#kontakt">
                  Zaplanujmy to razem <Arrow />
                </a>
              </div>
              <div className="steps">
                {[
                  [
                    "Porozmawiajmy",
                    "Wybierz rodzaj wydarzenia, datę i orientacyjną liczbę gości lub skontaktuj się z nami telefonicznie.",
                  ],
                  [
                    "Dopasujmy szczegóły",
                    "Omówimy przestrzeń, catering, aranżację i atrakcje. Przygotujemy indywidualną ofertę.",
                  ],
                  [
                    "Spotkajmy się na Polanie",
                    "Po zaakceptowaniu oferty i potwierdzeniu terminu zajmiemy się organizacją uzgodnionych elementów wydarzenia na miejscu.",
                  ],
                ].map(([t, d], i) => (
                  <div key={t}>
                    <span>0{i + 1}</span>
                    <div>
                      <h3>{t}</h3>
                      <p>{d}</p>
                    </div>
                  </div>
                ))}
              </div>
            </section>
            <section className="section faq">
              <div>
                <p className="eyebrow">WARTO WIEDZIEĆ.</p>
                <h2>
                  Najczęściej
                  <br />
                  <em>zadawane pytania.</em>
                </h2>
                <p>Nie widzisz odpowiedzi na swoje pytanie?</p>
                <a className="text-link" href="tel:+48887788951">
                  Po prostu zadzwoń <Arrow />
                </a>
              </div>
              <div>
                {faq.map(([q, a]) => (
                  <details key={q}>
                    <summary>
                      {q}
                      <span aria-hidden="true">+</span>
                    </summary>
                    <p>{a}</p>
                  </details>
                ))}
              </div>
            </section>
          </>
        )}
        <section id="kontakt" className="contact section">
          <div className="contact-copy">
            <p className="eyebrow">ZAPLANUJ WYDARZENIE W NOVA POLANA</p>
            <h2>
              Porozmawiajmy
              <br />
              <em>o Twoim wydarzeniu.</em>
            </h2>
            <p>
              Sprawdźmy termin i porozmawiajmy o szczegółach.
              <br />
              Oferta i cena ustalane indywidualnie.
            </p>
            <a className="contact-phone" href="tel:+48887788951">
              887 788 951 <Arrow />
            </a>
            <div className="address">
              <span aria-hidden="true">⌖</span>
              <div>
                Nova Polana Grill & Chill
                <br />
                {site.address}
                <br />
                Białystok
                <br />
                <a href={site.maps} target="_blank" rel="noreferrer">
                  Wyznacz trasę <Arrow />
                </a>
              </div>
            </div>
          </div>
          <div className="inquiry">
            <p className="eyebrow">TWÓJ PLAN WYDARZENIA</p>
            <h3>Zaplanuj wydarzenie.</h3>
            <p className="planner-intro">
              Wybierz okazję i podaj szczegóły. Na ich podstawie omówimy
              dostępność oraz indywidualną ofertę.
            </p>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                const fields = new FormData(e.currentTarget);
                setDate(String(fields.get("date") || ""));
                setSmsReady(true);
              }}
            >
              <fieldset className="event-types">
                <legend>01 / Rodzaj wydarzenia</legend>
                <div>
                  {[
                    "Wesele / poprawiny",
                    "Impreza firmowa",
                    "Urodziny i przyjęcia",
                    "Ognisko / grill",
                    "Inne wydarzenie",
                  ].map((t) => (
                    <button
                      type="button"
                      key={t}
                      aria-pressed={kind === t}
                      onClick={() => {
                        setKind(t);
                        setSmsReady(false);
                        setCopied(false);
                      }}
                    >
                      {t}
                      <span aria-hidden="true">{kind === t ? "✓" : "+"}</span>
                    </button>
                  ))}
                </div>
              </fieldset>
              <div className="form-row">
                <label>
                  02 / Planowany termin
                  <input
                    type="date"
                    name="date"
                    defaultValue={date}
                    onChange={(e) => {
                      setDate(e.target.value);
                      setSmsReady(false);
                      setCopied(false);
                    }}
                  />
                </label>
                <label>
                  03 / Liczba gości
                  <input
                    type="number"
                    min="1"
                    max="10000"
                    placeholder="np. 40"
                    value={guests}
                    onChange={(e) => {
                      setGuests(e.target.value);
                      setSmsReady(false);
                      setCopied(false);
                    }}
                  />
                </label>
              </div>
              <button className="button" type="submit">
                Przejdź do podsumowania <Arrow />
              </button>
              <p className="small-note">
                Bez zobowiązań. W kolejnym kroku zobaczysz podsumowanie i
                wybierzesz kontakt przez SMS lub telefon. Termin potwierdzamy po
                ustaleniu szczegółów.
              </p>
            </form>
            {smsReady && (
              <div className="sms-result" role="status">
                <p className="eyebrow">TWOJE WYDARZENIE W SKRÓCIE</p>
                <dl className="plan-summary">
                  <div>
                    <dt>Okazja</dt>
                    <dd>{kind}</dd>
                  </div>
                  <div>
                    <dt>Termin</dt>
                    <dd>
                      {date
                        ? date.split("-").reverse().join(".")
                        : "Do ustalenia"}
                    </dd>
                  </div>
                  <div>
                    <dt>Goście</dt>
                    <dd>{guests ? guests + " osób" : "Do ustalenia"}</dd>
                  </div>
                </dl>
                <p>
                  Wyślij szczegóły wiadomością lub zadzwoń — potwierdzimy
                  dostępność i omówimy ofertę.
                </p>
                <a
                  className="button"
                  href={`sms:+48887788951?body=${encodeURIComponent(sms)}`}
                >
                  Zapytaj o termin przez SMS <Arrow />
                </a>
                <a className="planner-call" href="tel:+48887788951">
                  Wolę zadzwonić: 887 788 951
                </a>
                <button
                  className="copy-button"
                  onClick={async () => {
                    try {
                      await navigator.clipboard.writeText(sms);
                      setCopied(true);
                    } catch {
                      setCopied(false);
                    }
                  }}
                >
                  {copied ? "Skopiowano treść" : "Kopiuj treść"}
                </button>
                <small>
                  Na komputerze skopiuj wiadomość i wyślij ją na 887 788 951.
                </small>
              </div>
            )}
          </div>
        </section>
      </main>
      <footer className="footer">
        <div className="footer-top">
          <a className="brand footer-brand" href="/">
            <img src="/images/logo-320.webp" alt="" />
            <span>
              Nova Polana<small>GRILL & CHILL</small>
            </span>
          </a>
          <p>Organizacja imprez okolicznościowych w centrum Biełegostoku.</p>
          <a href="#main" className="text-link">
            Do góry ↑
          </a>
        </div>
        <div className="footer-links">
          {services.map((s) => (
            <a key={s.slug} href="#okazje">
              {s.title} Białystok
            </a>
          ))}
        </div>
        <div className="footer-bottom">
          <span>© {new Date().getFullYear()} Nova Polana Grill & Chill</span>
          <span>Kopernika 58 C, Białystok</span>
          <span>Telefon i SMS: 887 788 951</span>
        </div>
      </footer>
      <div className="mobile-bar">
        <a href="tel:+48887788951">Zadzwoń</a>
        <a href="#kontakt">
          Zapytaj o termin <Arrow />
        </a>
      </div>
      {lightbox && (
        <dialog
          ref={dialog}
          className="lightbox"
          aria-label="Galeria zdjęć Nova Polana"
          onCancel={(e) => {
            e.preventDefault();
            closeGallery();
          }}
          onClick={(e) => {
            if (e.target === e.currentTarget) closeGallery();
          }}
          onKeyDown={(e) => {
            if (e.key === "ArrowRight")
              setActive((active + 1) % gallery.length);
            if (e.key === "ArrowLeft")
              setActive((active + gallery.length - 1) % gallery.length);
          }}
        >
          <button
            autoFocus
            className="close-gallery"
            onClick={closeGallery}
            aria-label="Zamknij galerię"
          >
            ✕
          </button>
          <div className="lightbox-inner">
            <img
              src={`/images/${currentPhoto[0]}-1920.webp`}
              alt={currentPhoto[1]}
            />
            <div className="lightbox-controls">
              <button
                onClick={() =>
                  setActive((active + gallery.length - 1) % gallery.length)
                }
                aria-label="Poprzednie zdjęcie"
              >
                ←
              </button>
              <p>
                {active + 1} / {gallery.length} — {currentPhoto[1]}
              </p>
              <button
                onClick={() => setActive((active + 1) % gallery.length)}
                aria-label="Następne zdjęcie"
              >
                →
              </button>
            </div>
          </div>
        </dialog>
      )}
    </>
  );
}
