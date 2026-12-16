// Edit here, then run node build.mjs. Amounts are integer US cents.
export const brand = 'CurveSonnet';
export const prices = {single:3999, compare:5499, pair:6999, freeShipping:6999};
export const usd = cents => '$' + (cents/100).toFixed(2);
export const shades = {Black:'#211e1d', Espresso:'#59352b', Cappuccino:'#bd8869'};

// Body measurements in inches. Leave dress=null until verified on samples.
export const sizes = {
  XS:  {bust:[31.5,33.5], waist:[24,26], hip:[34.5,36.5], dress:null},
  S:   {bust:[33.5,35.5], waist:[26,28], hip:[36.5,38.5], dress:null},
  M:   {bust:[35.5,38.5], waist:[28,31.5], hip:[38.5,41.5], dress:null},
  L:   {bust:[38.5,41.5], waist:[31.5,34.5], hip:[41.5,44.5], dress:null},
  XL:  {bust:[41.5,44.5], waist:[34.5,37.5], hip:[44.5,47.5], dress:null},
  '2XL':{bust:[44.5,47.5], waist:[37.5,41], hip:[47.5,50.5], dress:null},
  '3XL':{bust:[47.5,50.5], waist:[41,44.5], hip:[50.5,54], dress:null},
  '4XL':{bust:[50.5,54], waist:[44.5,48], hip:[54,57.5], dress:null},
  '5XL':{bust:[54,57.5], waist:[48,51.5], hip:[57.5,61], dress:null}
};
export const products = {
  backless:{
    name:'The Backless Bodysuit',
    description:'A seamless nylon thong bodysuit with slim straps and an open back. Smooth support at the waist keeps the focus on your dress.',
    cut:'Low back', line:'A low neckline in back and a thong cut keep edges out of sight under a slip dress.',
    compression:null, reviews:[], videos:[], models:{}, comparison:null, fitPhotos:[], closure:null
  },
  highback:{
    name:'The High-Back Bodysuit',
    description:'A seamless, open-bust bodysuit with a higher back and a short leg. Pair it with your own bra for coverage through the waist and hips.',
    cut:'High back', line:'A higher back adds coverage under knits. The open bust leaves room for your favorite bra.',
    compression:null, reviews:[], videos:[], models:{}, comparison:null, fitPhotos:[], closure:null
  }
};
export const shop = {
  email:'', company:'', origin:'', // example origin includes any path and a trailing /
  popularPair:false, // enable only with substantiated sales data
  provisional:true
};
