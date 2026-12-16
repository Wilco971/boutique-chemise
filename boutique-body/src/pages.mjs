import {shop,prices,usd,brand} from './catalog.mjs';
import {cta,esc,link,photo} from './layout.mjs';
import {chart} from './product.mjs';
const contact=link('contact.html','Contact us');
const returns=link('shipping.html#returns','Shipping &amp; Returns');
const address=shop.email?link('mailto:'+shop.email,shop.email):'Our support address will be available before orders open.';
const legalIntro='<p class="notice">Prelaunch policy preview. Ordering and payments are closed.</p>';
const info=(title,desc,body)=>({title,description:desc,content:`<article class="block narrow prose"><h1>${title}</h1>${body}</article>`});
export const pages={
 'size-guide':{title:'Shapewear size guide',description:'Check your bust, waist and hip measurements in inches and centimeters. Find a starting size for either bodysuit.',content:chart.replace('<h2>','<h1>').replace('</h2>','</h1>')+`<div class="center end">${cta('index.html#collection','Shop bodysuits')}</div>`},
 shipping:info('Shipping &amp; Returns','Free U.S. shipping from '+usd(prices.freeShipping)+'. Request a free size exchange or a refund within 60 days of delivery.',`
 ${legalIntro}<h2>U.S. shipping</h2>
 <p>We’ll ship from the United States to eligible U.S. addresses. Standard shipping is free on merchandise totaling ${usd(prices.freeShipping)} or more after discounts, before tax. One two-pack qualifies.</p>
 <p>For smaller orders, you’ll see the shipping cost before paying. We’re confirming processing times, service areas and transit estimates. We’ll show them before checkout opens. International shipping is unavailable.</p>
 <h2>Tracking your order</h2><p>You’ll receive a shipping email with a tracking link when your order ships. If a package is delayed, marked delivered but missing, damaged or incorrect, contact us with your order number so we can investigate and arrange a replacement or refund where applicable.</p>
 <h2 id="returns">60-Day Fit Guarantee</h2>
 <p>Need a different size? Ask within 60 days of delivery for a <strong>free size exchange</strong> in the same style and shade. We’ll cover standard U.S. shipping both ways. You can also choose a refund, including when your size is unavailable.</p>
 <h3>Try it on over underwear</h3><p>Keep tags and any hygiene seal attached. Return items clean, unworn beyond a try-on, unwashed and in their original packaging. These hygiene conditions don’t limit your rights if an item is faulty.</p>
 <h3>Start an exchange or return</h3>
 <ol><li>${contact} within 60 days using your order number, the item, and the size you want or your refund request.</li><li>Wait for return instructions and the correct address. For size exchanges, we’ll send a prepaid label. For a refund, we’ll confirm any return postage before you send the item. We cover shipping for incorrect or faulty items.</li><li>Pack the item securely and keep your carrier receipt. After inspection, we’ll confirm the exchange or issue the refund to your original payment method.</li></ol>
 <p>Refunds reflect the amount paid after discounts. For a partial bundle return we’ll confirm your item’s share before you mail it. Bank posting times vary. We’ll confirm the refund timeline and original shipping fee policy before launch. Applicable consumer rights always apply.</p>`),
 privacy:info('Privacy Policy','How this store preview uses local storage and handles fit measurements.',`
 ${legalIntro}<h2>Information on this device</h2><p>The bag and saved styles use local storage in this browser. A bag entry includes your selected style, shade, size and quantity. Waist and hip measurements are used on this page to suggest a size. We don’t save those measurements or send them to a server.</p>
 <h2>When you visit</h2><p>The host serving this preview may process technical information such as your IP address, browser, requested files and request time for delivery and security. This preview loads its own fonts and images and uses no advertising pixels or analytics.</p>
 <h2>Contact and control</h2><p>Clearing site data removes your saved choices. The preview has no account, checkout, mailing list or application database. If you send an email using your own mail provider, the recipient will see your address and what you include.</p>
 <p>We’ll identify the store operator, service providers, retention periods, applicable privacy rights and request channels before collecting customer data. ${contact} for privacy information. See our ${link('cookies.html','Cookies policy')}.</p>`),
 terms:info('Terms of Service','Terms for exploring this U.S. store preview and its size and product information.',`
 ${legalIntro}<h2>About this preview</h2><p>${esc(brand)} is a working name. You can try the fit guide and save a bag locally. These actions don’t place an order, reserve inventory or create a payment obligation.</p>
 <h2>Product information</h2><p>Prices are shown in U.S. dollars. Offers and availability are provisional. Images marked as AI illustrations show design concepts. Actual colors, construction and fit may differ. The measurements are estimates pending sample checks.</p>
 <h2>Orders and returns</h2><p>At launch, applicable tax, shipping and the final total will be shown before payment. Review ${returns} for the planned 60-day policy. Nothing here limits your rights under applicable law.</p>
 <h2>Use of the store</h2><p>Use this preview for personal evaluation. Please don’t redistribute images or materials without the rights holder’s permission. The operator’s legal details and effective terms will be provided before sales begin. ${contact} for assistance.</p>`),
 cookies:info('Cookies','Learn what this preview saves in your browser and how to clear it.',`<p>The store itself sets no cookies and runs no analytics or marketing trackers. The host may use its own security or access controls.</p><h2>Local storage</h2><p>The keys <code>fit.bag</code> and <code>fit.saved</code> keep your bag and favorite styles on this device until you remove them or clear site data. If storage is blocked, the page keeps your choices in memory only.</p><p>Remove individual items from your bag or tap the heart again to unsave a style. To start over, clear this site’s data in your browser settings.</p>${link('privacy.html','Privacy Policy')}`),
 contact:info('Contact us','Help with fit, shipping, exchanges, refunds and privacy questions.',`
 <p>We’re getting ready to open. ${address}</p><h2>Fit questions</h2><p>Start with the ${link('size-guide.html','size guide')} to compare your measurements. For questions about coverage, see the ${link('backless.html#faq','fit and care FAQs')}.</p>
 <h2>Orders and returns</h2><p>After launch, reply to your order confirmation with your order number and the item you need help with. Never include full card details. Read ${returns} for eligibility.</p>`),
 story:{title:'Our story',description:'Why we start with measurements, two silhouettes and three shades.',content:`<section class="split"><div class="visual">${photo('dress','Low-back satin dress',true)}<small class="credit">AI styling illustration</small></div>
 <div class="copy"><p class="eyebrow">Our story</p><h1>Start with<br><em>the outfit.</em></h1><p>That low-back dress you keep reaching for. The soft knit you wear to work. We started with the clothes in your closet and asked what you’d want underneath.</p><p>Our first collection pairs two cuts with three shades in XS–5XL. Tap a size and you’ll see its bust, waist and hip ranges together, so you can choose a first layer that fits your day.</p>${cta('index.html#collection','See both styles')}</div></section>`},
 creators:info('Create with us','A U.S. affiliate program for creators sharing honest bodysuit try-ons in sizes XS–5XL.',`
 <p>Show us how you get dressed. We’re preparing a U.S. affiliate program for adult creators who wear XS–5XL and want to share honest fit notes on TikTok Shop or Reels.</p>
 <h2>What to film</h2><p>Pick an outfit. Show the back, walk, sit down and tell us what you noticed. Keep lighting, camera angle and posture consistent. Skip body filters. We welcome criticism. You decide which personal measurements to share.</p>
 <h2>How it works</h2><p>Before you commit, we’ll agree in writing on product samples, commission, payment timing, content rights and any reposting. Disclose gifts and commissions clearly in the video and caption.</p>
 <h2>Prepare your introduction</h2><p>Include a public profile, one try-on link and your idea for a 20-second video. Leave your address and private measurements out.</p>
 <textarea readonly aria-label="Creator introduction" rows="5">Hi! My public profile is …
Here’s a try-on I made …
For this collection, I’d like to show …</textarea>
 <button type="button" class="btn" id="copy">Copy introduction</button><p role="status" id="copied"></p><p>${shop.email?address:'Applications will open after sample testing. Nothing is submitted on this page.'}</p>`)
};
