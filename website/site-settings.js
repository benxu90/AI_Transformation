// Settings for the whole website. This is the only file you need to edit to put
// in your name, your links and your dates. The main page, the session terms and
// the scorecard all read it.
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
  // tested yourself. Do the practice exercises before you write the second one.
  background: "",

  // The address firms can write to. It is shown on the page and in the session
  // terms, because a firm needs it to ask a question, to ask for the audit or to
  // claim the refund.
  email: "",

  // Where a firm books a working session: a scheduling page or a payment link.
  // While it is empty, the button turns into an email link.
  bookingUrl: "",

  // Optional. When you hold working sessions, for example "weekday mornings, Perth
  // time". Say whose time it is, because the states differ. The page leaves the
  // times out while this is empty.
  sessionTimes: "",

  // Optional. Where someone books a 15-minute call about a scorecard result.
  // The scorecard hides that button while this is empty.
  reviewCallUrl: "",

  // Optional. Your YouTube channel. The videos line is hidden while it is empty.
  youtubeUrl: "",

  // The month your prices apply from, for example "January 2027".
  pricesValidFrom: "",

  // The line about GST that stands beside your prices. Ask your accountant first.
  // Not registered for GST: "I am not registered for GST, so no GST is added."
  // Registered: "Prices include GST." Change every price to its total with GST
  // before you use that one, starting with launch_kit/2-price-sheet.md.
  gstLine: "",

  // For the session terms: the name and the number on your ABN record, and the
  // state or territory whose law applies. The ABN is also shown at the foot of
  // the main page.
  abnName: "",
  abn: "",
  homeState: "",

  // The day your session terms start, for example "1 February 2027". Fill it in
  // before bookingUrl, once a lawyer has reviewed the terms. While it is empty,
  // the terms page says that it is a draft, and no firm should pay under a draft.
  sessionTermsFrom: "",

  // The day you last read each fact on Anthropic's own pages. Check them again
  // before you put the site online. The sources are in launch_kit/product-facts.md.
  // The second date stands beside three facts: model training, where data is
  // stored, and the Xero and MYOB connections.
  seatPriceCheckedOn: "29 December 2026",
  trainingFactCheckedOn: "29 December 2026",

  // Change to true once you have taken Anthropic's free AI Fluency for Small
  // Business course and tried its Small Business plugin. The site then shows
  // the answer that compares your work with them.
  takenAnthropicCourse: false
};
