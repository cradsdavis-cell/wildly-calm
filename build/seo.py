"""Structured data (schema.org JSON-LD) and the sitemap, shared by build.py and retreats.py.

Facts only: everything here also appears in the visible page copy. Leave the Event's
offers out until there is a real ticket link (tickets_url in config.json).
"""
import json

SITE = 'https://wildlycalm.org'
INSTAGRAM = 'https://www.instagram.com/wildlycalmretreats/'
ORG_ID = SITE + '/#org'
# The ABN register entry (public, loads, names "Wildly Calm Incorporated"). It tells search
# engines and AI answers this is the Sydney men's retreats, not the other "Wildly Calm"s online.
ABR = 'https://abr.business.gov.au/ABN/View?id=11518768964'

# Founders. Only Sam has a public profile page with its own schema.org Person node
# (restlessoptimism.com, whose Person lists memberOf Wildly Calm), so only Sam gets an @id.
# Never add a profile URL here that hasn't been checked to load and to be this person.
SAM = {'@type': 'Person', '@id': 'https://restlessoptimism.com/#sam-davis', 'name': 'Sam Davis',
       'url': 'https://restlessoptimism.com/about'}
PEOPLE = {'Sam Davis': SAM}


def person(name):
    return PEOPLE.get(name, {'@type': 'Person', 'name': name})


ORG = {
    '@type': 'NGO',
    '@id': ORG_ID,
    'name': 'Wildly Calm',
    'legalName': 'Wildly Calm Incorporated',
    'url': SITE + '/',
    'logo': SITE + '/img/wc-logo-01.png',
    'image': SITE + '/img/hero-beach-croajingalong.jpg',
    'slogan': 'Nurture the man. Strengthen the boy.',
    'description': "Small outdoor retreats for men in their twenties and thirties: three days somewhere wild, something hard to do together, and honest conversation. A NSW not-for-profit incorporated association.",
    'email': 'wildlycalmretreats@gmail.com',
    'address': {'@type': 'PostalAddress', 'addressLocality': 'Sydney', 'addressRegion': 'NSW', 'addressCountry': 'AU'},
    'areaServed': {'@type': 'State', 'name': 'New South Wales'},
    'foundingDate': '2025',
    'founder': [person(n) for n in ('Lockie Ranson', 'Kieran Maguire', 'Sam Davis')],
    'taxID': '11 518 768 964',
    'sameAs': [INSTAGRAM, ABR],
}

NEXT_EVENT = {
    '@type': 'Event',
    '@id': SITE + '/retreats/barrington-river.html#event',
    'name': "Barrington River Men's Retreat",
    'description': 'Three days canoeing the Barrington River, NSW: paddling, camping by the water, fire at night and the circle. For men in their twenties and thirties. Small group, on purpose.',
    'startDate': '2026-12-04',
    'endDate': '2026-12-06',
    'eventStatus': 'https://schema.org/EventScheduled',
    'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
    'location': {'@type': 'Place', 'name': 'Barrington River',
                 'address': {'@type': 'PostalAddress', 'addressRegion': 'NSW', 'addressCountry': 'AU'}},
    'image': [SITE + '/img/river-bunya-wide.jpg'],
    'url': SITE + '/retreats/barrington-river.html',
    'organizer': {'@id': ORG_ID, '@type': 'Organization', 'name': 'Wildly Calm', 'url': SITE + '/'},
}


def event(tickets_url=''):
    ev = dict(NEXT_EVENT)
    if tickets_url:
        ev['offers'] = {'@type': 'Offer', 'url': tickets_url, 'availability': 'https://schema.org/InStock'}
    return ev


def script(graph):
    data = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + data.replace('</', '<\\/') + '\n</script>'


def home_jsonld(tickets_url=''):
    site = {'@type': 'WebSite', '@id': SITE + '/#website', 'name': 'Wildly Calm', 'url': SITE + '/',
            'inLanguage': 'en-AU', 'publisher': {'@id': ORG_ID}}
    return script([ORG, site])  # no upcoming event until the next retreat has dates


def breadcrumbs(name, path):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Wildly Calm', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Retreats', 'item': SITE + '/#proof'},
        {'@type': 'ListItem', 'position': 3, 'name': name, 'item': SITE + path},
    ]}


def sitemap(paths):
    urls = ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in paths)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')


def llms(retreats, posts=()):
    """llms.txt (https://llmstxt.org): a plain map of the site for AI assistants.
    Facts only, all of them already on the pages."""
    lines = [
        '# Wildly Calm', '',
        "> Wildly Calm runs small outdoor retreats for men in their twenties and thirties,",
        "> from Sydney, NSW: three days somewhere wild, something hard to do together, then",
        "> the honest conversations that don't happen at the pub. It is a NSW not-for-profit",
        "> incorporated association run by three co-founders, Lockie Ranson, Kieran Maguire",
        "> and Sam Davis. Peers, not counsellors: it is not therapy.", '',
        "- Next retreat: dates not set yet. Register interest on Instagram @wildlycalmretreats.",
        '- Contact: Instagram @wildlycalmretreats or wildlycalmretreats@gmail.com.',
        '- Need to talk to someone now: Lifeline 13 11 14, MensLine Australia 1300 78 99 78, emergency 000.', '',
        '## Pages', '',
        f'- [Wildly Calm]({SITE}/): the four steps every weekend follows, past retreats and how to register for the next retreat.',
        '', '## Past retreats', '',
    ]
    # Every retreat listed here has happened. Barrington stayed under "Pages" with only its
    # dates until Dec 2026, and AI answers then quoted it as the upcoming retreat after it ran.
    for r in retreats:
        lines.append(f"- [{r['name']}, {r['when']}]({SITE}/retreats/{r['slug']}.html): {r['seo_desc']}")
    lines.append(f"- [Barrington River, December 2026]({SITE}/retreats/barrington-river.html): three days canoeing the Barrington River, NSW, 4 to 6 December 2026. The most recent retreat; the next one's dates aren't set yet.")
    if posts:
        lines += ['', '## Blog', '', f'- [Blog]({SITE}/blog/): writing from the people behind Wildly Calm.']
        for p in posts:
            lines.append(f"- [{p['title']}, by {p['author']}]({SITE}/blog/{p['slug']}.html): {p['seo_desc']}")
    return '\n'.join(lines) + '\n'
