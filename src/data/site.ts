// One place for the facts that appear all over the site.
// Anything marked TODO is a placeholder that still needs a real value.

// Switches the home page, gallery order and link preview between the two looks.
// Change to 'summer' in spring and publish.
export const season: 'summer' | 'winter' = 'winter';
export const isWinter = (season as string) === 'winter';

export const site = {
  name: 'Guest House Poleska',
  tagline: 'A one-of-a-kind wooden cabin on a natural pool, in the mountains of Montenegro.',
  place: 'Opasanica, Komovi, Montenegro',

  guests: 6,
  bedrooms: 2,
  areaM2: 80,
  poolLengthM: 23,
  priceFrom: 85, // euro per night
  saunaSupplement: 15, // euro, must be booked in advance

  airbnbUrl: 'https://www.airbnb.com/rooms/1776275231628249640',
  // Neighbours' family restaurant in Opasanica (Sladja).
  restaurant: {
    name: 'Sladjina tradicionalna kuhinja',
    url: 'https://maps.app.goo.gl/V7THn4hhLLjPmy8bA',
    instagramUrl: 'https://www.instagram.com/sladjinadomacakuhinja/',
  },
  instagramUrl: 'https://www.instagram.com/guesthousepoleska/',
  instagramHandle: '@guesthousepoleska',

  // Trans Euro Trail (TET): the house sits on the Montenegro route. The TET name and logos are
  // protected by their owner, so we only link to the official site and never copy its logo or GPX files.
  tet: {
    homeUrl: 'https://transeurotrail.org/',
    montenegroUrl: 'https://transeurotrail.org/montenegro/',
  },

  // Cloudflare Web Analytics: cookieless visitor stats, so no cookie banner is needed.
  // The token is public (it ends up in every page); empty disables the script.
  cloudflareAnalyticsToken: 'fa30c4c2f75c4938a43e07988f22766b',

  // Hospitable direct-booking widget (shown on the Book page).
  hospitable: {
    siteUuid: 'a2cc3de3-43fd-49d9-b3af-d908aed2e11f',
    propertyId: '2498157',
    theme: 'multi',
  },

  // No email address is shown on the site: visitors use the contact form.
  // Web3Forms (web3forms.com) relays each message to guesthousepoleska@gmail.com, so that
  // address never appears in the site's code or markup. The access key below is a public
  // alias for that inbox, not a secret: https://docs.web3forms.com/getting-started/installation
  whatsapp: '', // e.g. '+38269000000'; leave empty to hide the WhatsApp link
  formEndpoint: 'https://api.web3forms.com/submit',
  web3formsKey: '62f5f5d3-36b5-4095-8286-25a2e53cb11d',
};

export interface NavItem {
  href: string;
  label: string;
  children?: NavItem[]; // shown as a dropdown in the header
}

export const nav: NavItem[] = [
  { href: '/cabin/', label: 'The cabin' },
  { href: '/outdoors/', label: 'Pool & outdoors' },
  {
    href: '/explore/',
    label: 'Explore',
    children: [
      { href: '/explore/', label: 'Things to do' },
      { href: '/explore/#eat', label: 'Eat like a local' },
      { href: '/explore/#getting-here', label: 'Getting here' },
      { href: '/trans-euro-trail/', label: 'TET riders' },
    ],
  },
  { href: '/book/', label: 'Book' },
  { href: '/contact/', label: 'Contact' },
];
