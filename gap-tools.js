function compareProteinCost(price, servings, protein) {
  if (![price, servings, protein].every(n => Number.isFinite(n) && n > 0)) throw new Error('Use positive numbers for every field.');
  const serving = price / servings;
  return {serving, per25: serving * 25 / protein};
}
function findSweeteners(text) {
  const dictionary = [
    ['Stevia-related term', /\b(?:stevia|steviol(?: glycosides?)?|stevioside|rebaudioside(?:s)?|reb[ -]?[amd])\b/i],
    ['Monk fruit / luo han guo', /\b(?:monk[ -]?fruit|luo han guo)\b/i],
    ['Sucralose', /\bsucralose\b/i], ['Aspartame', /\baspartame\b/i],
    ['Acesulfame potassium / Ace-K', /\b(?:acesulfame(?:[ -](?:potassium|k))?|ace[ -]?k)\b/i],
    ['Sugar alcohol term', /\b(?:erythritol|xylitol|sorbitol|maltitol|mannitol|isomalt)\b/i],
    ['Sugar / syrup / honey term', /\b(?:sugar|sucrose|dextrose|fructose|honey|syrup|agave)\b/i],
    ['Allulose', /\ballulose\b/i]
  ];
  return dictionary.filter(([,pattern]) => pattern.test(text)).map(([name])=>name);
}
if (typeof module !== 'undefined') module.exports = {compareProteinCost, findSweeteners};
if (typeof document !== 'undefined') {
  document.querySelector('#protein-cost')?.addEventListener('submit', event => {
    event.preventDefault(); const data = new FormData(event.currentTarget);
    const output = document.querySelector('#protein-cost-result');
    try {
      const a=compareProteinCost(Number(data.get('aPrice')),Number(data.get('aServings')),Number(data.get('aProtein')));
      const b=compareProteinCost(Number(data.get('bPrice')),Number(data.get('bServings')),Number(data.get('bProtein')));
      output.textContent=`A: $${a.serving.toFixed(2)} per serving; $${a.per25.toFixed(2)} per 25g protein. B: $${b.serving.toFixed(2)} per serving; $${b.per25.toFixed(2)} per 25g protein. These are cost comparisons, not suitability rankings.`;
    } catch(error) { output.textContent=error.message; }
  });
  document.querySelector('#sweetener-check')?.addEventListener('submit', event=>{
    event.preventDefault(); const matches=findSweeteners(document.querySelector('#ingredient-text').value);
    document.querySelector('#sweetener-result').textContent=matches.length ? 'Terms found: '+matches.join('; ')+'. Check the complete current label; this does not evaluate safety or allergies.' : 'No dictionary match found. This does not verify that the product is stevia-free or unsweetened. Check the complete label and manufacturer information.';
  });
}
