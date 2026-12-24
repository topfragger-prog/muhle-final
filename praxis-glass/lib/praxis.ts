/** Stammdaten der Praxis. Quelle: praxis-final/_build/config.py. Nur hier ändern. */
export const PRAXIS = {
  name: 'Dr. med. Hildegard Muhle',
  kurz: 'Dr. med. Muhle',
  strasse: 'Ludwig-Wilhelm-Platz 7',
  plz: '76530',
  ort: 'Baden-Baden',
  tel: '07221 - 3 579 543',
  telHref: 'tel:+4972213579543',
  telSchema: '+49 7221 3579543',
  fax: '07221 - 3 579 544',
  mail: 'praxis@drmuhle.com',
  zeiten: '09:00–17:00',
  doctolib:
    'https://www.doctolib.de/allgemeinmedizin/baden-baden/hildegard-muhle/booking/new-patient?specialityId=1286&pid=practice-717969&source=profile',
  karte:
    'https://www.google.com/maps/search/?api=1&query=Ludwig-Wilhelm-Platz%207%2C%2076530%20Baden-Baden',
  parken: [
    { name: 'Parkhaus Augustaplatz', adresse: 'Augustaplatz 3' },
    { name: 'Parkhaus Lichtentaler Straße', adresse: 'Lichtentaler Straße 41' },
  ],
} as const;

export const DOMAIN = (process.env.NEXT_PUBLIC_SITE_URL || 'https://www.drmuhle.com').replace(/\/$/, '');
