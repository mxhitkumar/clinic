#!/usr/bin/env python3
"""Builds the site: src/pages/*.html + shared header/footer -> HTML files at the repo root.

Run after editing anything in src/:  python3 src/build.py
Do not edit the generated index.html files by hand.
"""
import html
import json
import re
from pathlib import Path

SRC = Path(__file__).parent
ROOT = SRC.parent
SITE = "https://kldental.in"  # the www address redirects here
UPDATED = "2026-12-20"  # sitemap date; change when page content changes

PHONE = "+918708917519"
PHONE_TEXT = "+91 87089 17519"
WHATSAPP = "https://wa.me/918708917519?text=Hello%20K.L.%20Dental%2C%20I%20would%20like%20to%20book%20an%20appointment."
MAP_LINK = "https://www.google.com/maps/place/?q=place_id:ChIJy_eZeY2FEjkRjUGSndbWmV8"
EMAIL = "Kldental.official@gmail.com"
SIZES = json.loads((SRC / "image-sizes.json").read_text())

NAV = [("/services/", "Treatments"), ("/about-doctor/", "Doctor"), ("/echs-dental-treatment/", "ECHS"),
       ("/nabh/", "NABH"), ("/gallery/", "Gallery"), ("/contact/", "Contact")]

# url: (source file, short name, title, description)
PAGES = {
    "/": ("home", "Home",
          "K.L. Dental | ECHS & NABH Clinic in Charkhi Dadri",
          "ECHS empanelled, NABH accredited dental clinic in Charkhi Dadri. Dr. Saurabh Singhal: implants, root canal, braces, crowns. Call 87089 17519."),
    "/about-doctor/": ("about-doctor", "Our Doctor",
          "Dr. Saurabh Singhal, Dentist in Charkhi Dadri",
          "Dr. Saurabh Singhal, BDS, FAOI, MAOI: dental surgeon and implantologist in Charkhi Dadri, running K.L. Dental since 2015."),
    "/services/": ("services", "Treatments",
          "Dental Treatments in Charkhi Dadri | K.L. Dental",
          "Root canal treatment, dental implants, braces, crowns and bridges, and general dentistry at K.L. Dental, Charkhi Dadri."),
    "/services/root-canal-treatment/": ("root-canal", "Root Canal Treatment",
          "Root Canal Treatment in Charkhi Dadri | K.L. Dental",
          "Rotary root canal treatment (RCT) in Charkhi Dadri by Dr. Saurabh Singhal: what happens, when you need it and aftercare."),
    "/services/dental-implants/": ("implants", "Dental Implants",
          "Dental Implants in Charkhi Dadri | Dr. Saurabh Singhal",
          "Dental implants in Charkhi Dadri by an Academy of Oral Implantology Fellow. Replace one tooth, several or a full arch."),
    "/services/braces/": ("braces", "Braces & Alignment",
          "Braces in Charkhi Dadri for Teens & Adults | K.L. Dental",
          "Braces and orthodontic treatment in Charkhi Dadri for children, teenagers and adults at K.L. Dental."),
    "/services/crowns-bridges/": ("crowns", "Crowns & Bridges",
          "Dental Crowns & Bridges in Charkhi Dadri | K.L. Dental",
          "Tooth caps and bridges in Charkhi Dadri to protect weak teeth and fill gaps, at K.L. Dental."),
    "/services/dentures/": ("dentures", "Dentures",
          "Dentures in Charkhi Dadri | Full & Partial | K.L. Dental",
          "Complete, partial and implant-supported dentures at K.L. Dental, Charkhi Dadri. How they are made and how to care for them."),
    "/services/teeth-cleaning-gum-care/": ("cleaning", "Teeth Cleaning & Gum Care",
          "Teeth Cleaning & Gum Treatment in Charkhi Dadri",
          "Scaling, polishing and treatment for bleeding gums at K.L. Dental, Charkhi Dadri. Signs of gum disease and what to expect."),
    "/services/tooth-pain-emergency/": ("emergency", "Tooth Pain & Emergencies",
          "Emergency Dentist in Charkhi Dadri | Tooth Pain Help",
          "Severe tooth pain, swelling or a broken tooth in Charkhi Dadri: what to do now, and call K.L. Dental on 87089 17519."),
    "/hi/": ("hindi", "हिंदी",
          "चरखी दादरी में दांतों का अस्पताल | ECHS | K.L. Dental",
          "चरखी दादरी में ECHS पैनल और NABH मान्यता प्राप्त डेंटल क्लिनिक। डॉ. सौरभ सिंघल। अपॉइंटमेंट के लिए 87089 17519 पर कॉल करें।"),
    "/tooth-care/": ("tooth-care", "Tooth Care Guide",
          "Tooth Pain Relief & Teeth Care Tips | K.L. Dental",
          "What to do when a tooth hurts, when to go to hospital, and daily habits that keep teeth and gums healthy. From K.L. Dental, Charkhi Dadri."),
    "/echs-dental-treatment/": ("echs", "ECHS Dental Treatment",
          "ECHS Dental Clinic in Charkhi Dadri, Haryana | K.L. Dental",
          "K.L. Dental is on the ECHS panel: dental treatment for ex-servicemen and their dependants in Charkhi Dadri."),
    "/nabh/": ("nabh", "NABH Accreditation",
          "NABH Accredited Dental Clinic in Charkhi Dadri | K.L. Dental",
          "K.L. Dental is a NABH accredited dental clinic in Charkhi Dadri. What the accreditation means for patient safety and care."),
    "/gallery/": ("gallery", "Gallery",
          "Gallery: Cases & Fellowship | K.L. Dental Charkhi Dadri",
          "X-rays from root canal cases, implant denture work and Dr. Saurabh Singhal's AOI Fellowship convocation."),
    "/contact/": ("contact", "Contact",
          "Contact & Appointment | K.L. Dental Charkhi Dadri",
          "Book a dental appointment in Charkhi Dadri. K.L. Dental, Old Anaj Mandi, near Shiv Mandir. Call or WhatsApp 87089 17519."),
}

CLINIC = {
    "@type": "Dentist",
    "@id": SITE + "/#clinic",
    "name": "K.L. Dental",
    "url": SITE + "/",
    "telephone": PHONE,
    "email": EMAIL,
    "image": SITE + "/assets/img/brand/share.jpg",
    "logo": SITE + "/assets/img/brand/icon-512.png",
    "address": {"@type": "PostalAddress", "streetAddress": "Old Anaj Mandi, Near Shiv Mandir",
                "addressLocality": "Charkhi Dadri", "addressRegion": "Haryana",
                "postalCode": "127306", "addressCountry": "IN"},
    "geo": {"@type": "GeoCoordinates", "latitude": 28.596959, "longitude": 76.281997},
    "hasMap": MAP_LINK,
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "opens": "09:30", "closes": "19:00",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]}],
    "areaServed": [{"@type": "City", "name": "Charkhi Dadri"}, {"@type": "State", "name": "Haryana"}],
    "medicalSpecialty": "Dentistry",
    "knowsLanguage": ["hi", "en"],
    "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "accreditation",
                      "name": "NABH accreditation"},
    "availableService": [{"@type": "MedicalProcedure", "name": n} for n in (
        "Root canal treatment", "Dental implants", "Braces", "Crowns and bridges", "Dentures",
        "Teeth cleaning and gum care", "Emergency dental care")],
    "sameAs": ["https://www.facebook.com/k.L.DentalCareCharkhiDadri", "https://www.instagram.com/k.l.dental/"],
    "employee": {"@id": SITE + "/about-doctor/#doctor"},
}
DOCTOR = {
    "@type": "Person",
    "@id": SITE + "/about-doctor/#doctor",
    "name": "Dr. Saurabh Singhal",
    "jobTitle": "Dental Surgeon and Implantologist",
    "image": SITE + "/assets/img/doctor/dr-saurabh-singhal-cutout.webp",
    "alumniOf": "D.A.V. Centenary Dental College, Yamuna Nagar",
    "memberOf": "Academy of Oral Implantology",
    "worksFor": {"@id": SITE + "/#clinic"},
}


def img(match):
    """{{img path|alt}} -> <img> with real width/height, lazy unless the path starts with '!'."""
    path, alt = match[1], match[2]
    eager = path.startswith("!")
    path = path.lstrip("!")
    width, height = SIZES[path]
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="/assets/img/{path}" alt="{html.escape(alt)}" width="{width}" height="{height}" {loading}>'


def render(url, body, title, description, name, schema):
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=page" if href == url else ""}>{label}</a></li>'
        for href, label in NAV)
    crumbs = ""
    if url not in ("/", None):
        trail = [("/", "Home")]
        if url.startswith("/services/") and url != "/services/":
            trail.append(("/services/", "Treatments"))
        trail.append((url, name))
        links = " / ".join(f'<a href="{h}">{n}</a>' for h, n in trail[:-1])
        crumbs = f'<nav class="crumbs wrap" aria-label="Breadcrumb">{links} / <span>{name}</span></nav>'
        schema = schema + [{"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": SITE + h}
            for i, (h, n) in enumerate(trail, 1)]}]
    alternates = ""
    if url in ("/", "/hi/"):
        alternates = "".join(f'<link rel="alternate" hreflang="{code}" href="{SITE}{href}">'
                             for code, href in (("en-IN", "/"), ("hi-IN", "/hi/"), ("x-default", "/")))
    values = {
        "lang": "hi-IN" if url == "/hi/" else "en-IN", "alternates": alternates,
        "title": html.escape(title), "description": html.escape(description),
        "canonical": f'<link rel="canonical" href="{SITE}{url}">' if url else '<meta name="robots" content="noindex">',
        "url": SITE + (url or "/"), "nav": nav, "crumbs": crumbs, "body": body,
        "schema": json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False),
    }
    page = (SRC / "layout.html").read_text()
    for key, value in values.items():
        page = page.replace("{{%s}}" % key, value)
    page = page.replace("{{cta}}", (SRC / "pages" / "_cta.html").read_text())
    page = page.replace("{{tiles}}", (SRC / "pages" / "_tiles.html").read_text())
    page = page.replace("{{hospital}}", (SRC / "pages" / "_hospital.html").read_text())
    page = page.replace("{{form}}", (SRC / "pages" / "_form.html").read_text())
    for key, value in {"phone": PHONE, "phone_text": PHONE_TEXT, "whatsapp": WHATSAPP,
                       "map": MAP_LINK, "email": EMAIL}.items():
        page = page.replace("{{%s}}" % key, value)
    page = re.sub(r"\{\{img ([^|}]+)\|([^}]*)\}\}", img, page)
    assert "{{" not in page, f"unfilled placeholder on {url}: {page[page.index('{{'):][:60]}"
    return page


def main():
    for url, (source, name, title, description) in PAGES.items():
        body = (SRC / "pages" / f"{source}.html").read_text()
        out = ROOT / url.strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(url, body, title, description, name, [CLINIC, DOCTOR]))
    missing = (SRC / "pages" / "404.html").read_text()
    (ROOT / "404.html").write_text(
        render(None, missing, "Page not found | K.L. Dental", "Page not found.", "Not found", [CLINIC]))
    urls = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in PAGES)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nDisallow: /src/\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"built {len(PAGES)} pages + 404")


if __name__ == "__main__":
    main()
