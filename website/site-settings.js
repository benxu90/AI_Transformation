// Settings for the whole website. This is the only file you need to edit to put
// in your name, your links and your dates. The main page and the scorecard both
// read it.
//
// Put each value between the quotation marks, all on one line, and keep the comma
// after it. Do not put a quotation mark (") inside a text. Leave a value empty
// ("") if you do not have it yet: the site then shows a bracketed placeholder or
// leaves the line out, and the preview bar on the main page lists what is missing.
window.SITE_SETTINGS = {

  // Your own name.
  yourName: "",

  // Your business name. Leave it empty until you have chosen one: the site uses
  // your own name in its place.
  firmName: "",

  // Two true sentences: one on your background, one on what you have built and
  // tested.
  background: "",

  // The address firms can write to. It is shown on the page. Fill it in even if
  // you have a booking link, so that a firm with a question can ask.
  email: "",

  // Where a firm books a working session: a scheduling page or a payment link.
  // While it is empty, the button turns into an email link.
  bookingUrl: "",

  // Optional. Where someone books a 15-minute call about a scorecard result.
  // The scorecard hides that button while this is empty.
  reviewCallUrl: "",

  // Optional. Your YouTube channel. The videos line is hidden while it is empty.
  youtubeUrl: "",

  // The month your prices apply from, for example "January 2027".
  pricesValidFrom: "",

  // The day you last read each fact on Anthropic's own pages. Check them again
  // before you publish. The sources are in launch_kit/product-facts.md.
  seatPriceCheckedOn: "December 27, 2026",
  trainingFactCheckedOn: "December 26, 2026",

  // Change to true once you have taken Anthropic's free AI Fluency for Small
  // Business course and tried its Small Business plugin. The site then shows
  // the answer that compares your work with them.
  takenAnthropicCourse: false
};
