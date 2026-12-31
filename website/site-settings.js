// Settings for the whole website. This is the only file you need to edit to put
// in your name, your links and your dates. All four pages read it: the main page,
// the details, the session terms and the scorecard.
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

  // The address people can write to. The main page, the details page and the
  // session terms show it, because a visitor needs it to ask a question, to ask
  // for the audit or to claim the refund.
  email: "",

  // Where someone books a working session: a scheduling page or a payment link.
  // While it is empty, or while sessionTermsFrom is empty, the button is an email link,
  // so the site can go online before anyone can book.
  bookingUrl: "",

  // Optional. When you hold working sessions, for example "weekday mornings, Perth
  // time". Say whose time it is, because the states differ. The details page leaves
  // the times out while this is empty.
  sessionTimes: "",

  // Optional. Where someone books a 15-minute call about a scorecard result.
  // The scorecard hides that button while this or sessionTermsFrom is empty.
  reviewCallUrl: "",

  // Optional. Your YouTube channel. The videos line is hidden while it is empty.
  youtubeUrl: "",

  // The month your prices apply from, for example "January 2027".
  pricesValidFrom: "",

  // The line about GST that stands beside your prices.
  // Not registered for GST: "I am not registered for GST, so no GST is added."
  // Registered: "Prices include GST." Change every price to its total with GST
  // before you use that one, starting with launch_kit/2-price-sheet.md.
  gstLine: "I am not registered for GST, so no GST is added.",

  // For the session terms: the name and the number on your ABN record, and the
  // state or territory whose law applies. The ABN is also shown at the foot of
  // the main page and the details page.
  abnName: "",
  abn: "",
  homeState: "",

  // The day your session terms start, for example "1 February 2027". Fill it in on
  // that day, not earlier, because it opens the booking. A lawyer must have reviewed
  // the terms. While it is empty, visitors can write to you but not book, and the
  // copy that goes online leaves the draft terms out.
  sessionTermsFrom: "",

  // Change to true once a lawyer has reviewed the free policy template. Until
  // then the site does not offer it.
  policyTemplateReviewed: false,

  // The day you last read each fact on Anthropic's own pages. Check them again
  // before you put the site online. The sources are in launch_kit/product-facts.md.
  // The second date stands beside two facts: model training, and where data is
  // stored.
  seatPriceCheckedOn: "29 December 2026",
  trainingFactCheckedOn: "29 December 2026",

  // Change to true once you have taken Anthropic's free AI Fluency for Small
  // Business course. The details page then shows one more answer, which
  // compares your work with the course.
  takenAnthropicCourse: false
};
