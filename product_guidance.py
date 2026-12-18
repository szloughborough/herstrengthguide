"""Reader decisions based on the specific package and published source notes.

Serving calculations illustrate shopping and meal planning, never a suggested
dose or number of shakes. Comparison text is paired with DATA in product_showcase.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Guide:
    lead: str
    question: str
    answer: str
    comparison: str
    situation: str
    example: str
    steps_title: str
    steps: tuple
    review: str
    link: tuple
    source: str
    takeaway: str

SOURCES = {
    'creatine': ('https://pubmed.ncbi.nlm.nih.gov/42141930/', 'Research on creatine and resistance training after menopause'),
    'protein': ('https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-Consumer/', 'NIH guide to dietary protein and exercise'),
    'allergy': ('https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/food-allergies', 'FDA guide to checking food allergens'),
}
GUIDANCE = {
'B0D64HBCQF': Guide(
    'Already lifting twice a week? This plain powder lets you keep creatine separate from breakfast or a protein shake.',
    'Do I need creatine for my first workout at 50?',
    'You can start with the weights you have. If you’re still finding time to train, put two sessions on your calendar first. Once you have a routine, this single-ingredient option makes it easy to see exactly how much creatine you’re adding.',
    'Each lists 5 g per serving and 60 servings. Legion describes a single ingredient. Sunwarrior lists a 300 g tub. With the same serving count, a $6 difference in checkout price works out to 10¢ per serving.',
    'What if my shake already contains creatine?',
    'Turn the tub around and look for creatine monohydrate. If a blend lists several ingredients under one combined weight, you can’t tell how much creatine you’re already getting. Hold off on a second product until you know.',
    'Before you open the 60-serving tub',
    (('Check your other powders', 'Include pre-workout mixes and protein blends when you check for duplicate creatine.'),
     ('Find the right package', 'Legion also offers 100 servings. Check the count before comparing prices or setting up a repeat order.'),
     ('Read the mixing line', 'Amazon lists 10–12 fl oz of a beverage for one labeled serving. The 5 g figure describes the product. Your own intake is a separate decision.')),
    'If reviewers mention grit, look for the amount of liquid they used and whether they describe this plain monohydrate or a flavored blend.',
    ('/guides/creatine-basics/#creatine-dosage','Understand serving size and daily intake'), 'creatine',
    'Check your other supplements for creatine before adding a separate tub.'),
'B09MR5D5YS': Guide(
    'A 300 g tub for someone tracking strength from week to week who wants an unflavored mix with a clear serving count.',
    'What should I track if I start taking creatine?',
    'Pick one lift you repeat, such as a dumbbell row. Write down the weight, reps and how the last rep felt. That gives you a useful reference if the number on the scale changes. A training log can show progress, though it can’t isolate the effect of this powder.',
    'Both tubs list 5 g per serving. Sunwarrior’s directions start at 8 fl oz and Legion’s at 10 fl oz. If your usual glass holds 8 oz, that difference may matter more to you than the word “micronized.”',
    'Does research after menopause apply to this tub?',
    'A review of seven trials in postmenopausal women found modest average gains in lean mass and strength, especially alongside resistance training. The women averaged about 62 years old. The results don’t predict your response in your 40s or establish a benefit specific to Sunwarrior.',
    'Keep the label and your training log straight',
    (('Check the arithmetic', 'The label lists 60 servings of 5 g each. That accounts for the 300 g in this tub.'),
     ('Choose a glass', 'The listing suggests one scoop in 8–12 fl oz of a beverage. Check the serving measure on the tub you receive.'),
     ('Store it away from heat', 'The listing says to avoid heat and direct light. Leave the tub at home if your gym bag spends the afternoon in a hot car.')),
    'Separate comments about how the powder mixes from claims about strength. A reviewer who also changed her training program can’t tell you what the powder alone did.',
    ('/guides/creatine-basics/#creatine-weight-and-tolerance','Read about weight changes and tolerance'), 'creatine',
    'The 300 g tub contains 60 labeled servings. Compare price per serving with Legion.'),
'B07HHJ1CHX': Guide(
    'For late training nights when dinner was light and a vanilla dairy shake would fill a gap.',
    'Do I need a bedtime shake after an evening class?',
    'If dinner already covered your protein needs, you can skip the extra shake. If you regularly get home late and your usual dinner is toast and fruit, compare this milk-based powder with a snack you already enjoy, such as Greek yogurt.',
    'Both are French Vanilla. Casein+ uses milk protein and lists stevia. Egg+ uses egg white. Choose by which foods you tolerate, then compare the actual French Vanilla panels before paying for either one.',
    'Would a second tub solve anything?',
    'If whey already works for your evening snack, moving a workout to 7 p.m. doesn’t by itself justify buying casein too. Consider this version if you prefer a dairy option with vanilla and stevia and can verify its protein content.',
    'Plan a late-evening snack',
    (('Start with dinner', 'Include the protein in your evening meal before deciding whether you want a shake.'),
     ('Check the French Vanilla panel', 'The manufacturer gives different protein figures across flavors and sections. Use the panel on this tub for your meal log.'),
     ('Count your mixer separately', 'The listing gives 8–10 fl oz of water, milk or another beverage per serving. If you use milk, include its protein when adding up the snack.')),
    'For an evening shake, look for French Vanilla reviews that specify the liquid and mixing method. A blender with milk can give a different texture from a shaker with water.',
    ('/guides/choosing-protein/#meals-and-protein-needs','Check what dinner already provides'), 'protein',
    'Choose French Vanilla only if milk and stevia work for you.'),
'B005P0JMH2': Guide(
    'Considering unflavored whey for a breakfast smoothie? Check the milk and soy information on this 2 lb package first.',
    'Does a 26 g serving give me 26 g of protein?',
    'The manufacturer lists 19 g of protein in 26 g of powder. If the rest of your breakfast contributes 8 g, that makes 27 g in the bowl or glass. Use your own food labels for the calculation. This example is not a breakfast target.',
    'Each lists 19 g of protein per serving. Whey Factors comes from milk. Warrior Blend is a plant blend labeled unsweetened. The difference that matters here is the ingredient list, especially if you avoid milk or soy.',
    'What if I avoid soy?',
    'The manufacturer highlights whey concentrate. The Amazon ingredient field also lists isolate and soy lecithin and declares milk and soy. If soy is a concern, pause here and check the current package with the manufacturer. The enzyme blend doesn’t resolve an allergen question.',
    'Count the protein in your smoothie',
    (('Resolve the label difference', 'Look for milk, soy and soy lecithin on the current unflavored 2 lb package before using it.'),
     ('Measure powder and protein separately', 'If your package agrees with the manufacturer, record 19 g of protein for a 26 g serving of powder.'),
     ('Add the other ingredients', 'For a plain shake the retailer lists at least 6 fl oz of water per scoop. For a smoothie, add the protein in your milk or yogurt separately.')),
    'A comment about digestive comfort can’t settle the soy discrepancy. Check whether the review shows the ingredients on a recent unflavored 2 lb package.',
    ('/guides/without-sweeteners/#allergen-check','Check the allergen statement'), 'allergy',
    'Resolve the milk and soy labeling before comparing prices.'),
'B0F978DLDW': Guide(
    'A French Vanilla option if you prefer egg white to whey and want a quick breakfast after a morning lift.',
    'Is a switch from whey to egg white worth it?',
    'It may be if you like eggs and want a different protein source for rushed mornings. If you already have time for eggs at breakfast, compare the cost and convenience of your usual meal with a 20-serving tub.',
    'Egg+ and NATURELO each list 20 servings. Egg+ uses egg white, while NATURELO combines pea and brown rice with stevia. If you eat a plant-only diet, Egg+ is off the shortlist.',
    'What if dairy is the reason I’m switching?',
    'A preference for less dairy and a milk allergy call for different checks. For an allergy, read the full ingredient and cross-contact information and ask the manufacturer about any uncertainty. Egg is itself a major allergen.',
    'Check the vanilla tub before class',
    (('Match the flavor', 'The Amazon title says Vanilla. Confirm French Vanilla and 20 servings on the actual package before using its nutrition facts.'),
     ('Check the protein line', 'The listing mentions 22 g. Use the matching panel to verify that amount before adding it to your breakfast total.'),
     ('Plan for the equipment you have', 'Read the mixing directions before packing a shaker. If you need a blender and only have one at home, plan to mix there.')),
    'Look for egg-white powder reviews that name the flavor and describe foaming in a shaker. Reports about whey from the same brand won’t answer that question.',
    ('/comparisons/protein-types/','Compare egg, dairy and plant proteins'), 'allergy',
    'Verify the French Vanilla panel and check the egg-allergen information.'),
'B09K29LFJV': Guide(
    'A plant-based vanilla shake for busy mornings, especially if you already know you like stevia.',
    'Will this make my fruit smoothie too sweet?',
    'The manufacturer lists organic stevia. If fruit already gives you all the sweetness you want, compare an unsweetened blend first. If you usually add a sweetened mixer, try an unsweetened one before adding anything else.',
    'Both packs list 20 servings. NATURELO uses pea and brown rice, while Egg+ comes from egg whites. For a plant-based breakfast, the next decision is whether you want the vanilla and stevia already mixed in.',
    'Can I use the chocolate nutrition numbers?',
    'The manufacturer page mixes vanilla imagery with chocolate details. For a meal log, use the vanilla panel. Amazon’s title mentions 22 g of protein, but the product page doesn’t settle the complete vanilla formula.',
    'Build a vanilla breakfast you’ll use',
    (('Read the sweeteners first', 'Check the vanilla ingredient list for stevia. If you want to control all the sweetness yourself, start with an unsweetened powder.'),
     ('Start with a plain mixer', 'Amazon describes one scoop in 8–12 fl oz of a beverage. A plain base lets you judge the sweetness before adding fruit.'),
     ('Size the purchase to your week', 'If you use two labeled servings a week, a 20-serving pack lasts ten weeks. Consider that before setting up a monthly delivery.')),
    'Check whether a vanilla reviewer used water, sweetened plant milk or fruit. That context makes comments about stevia aftertaste more useful.',
    ('/guides/without-sweeteners/#ingredient-checker','Check a vanilla ingredient list'), 'protein',
    'Choose this blend if you want pea and rice protein with stevia.'),
'B0GV1M27QX': Guide(
    'For the trip home from the gym when a cold lemon drink sounds better than a thick shake.',
    'Will it work in the bottle I take to class?',
    'The directions call for 16 fl oz of cold water before you add the powder. A 16 oz bottle filled to the rim leaves little room to shake. A larger bottle is a practical advantage if you mix at the gym.',
    'Lemon Ice lists 19 g of protein and Classic Plus Chocolate lists 17 g. The 2 g difference is small compared with the everyday choice between a cold lemon drink and a chocolate shake. The chocolate pack has twice as many servings.',
    'What if I just need water after lifting?',
    'If you have lunch planned and it covers your protein needs, water may be all you want to pack. Lemon Ice is a pea protein drink with stevia and monk fruit. Its clear appearance tells you nothing about electrolyte replacement.',
    'Mix Lemon Ice away from home',
    (('Check the bottle size', 'Look for a 16 fl oz mark with extra room above it. A small coffee tumbler may be too tight.'),
     ('Use cold water', 'The retailer lists one scoop with 16 fl oz of cold water. Stir or shake according to the current package.'),
     ('Compare the price per drink', 'For this 15-serving pack, divide the checkout total by 15. Compare that result with the price of a drink you would otherwise buy on your way home.')),
    'For useful feedback on tartness, look for Lemon Ice mixed with the listed 16 fl oz of cold water. Other flavors and smaller water volumes change the comparison.',
    ('/guides/choosing-protein/#cost-per-25g','Compare the cost of equal amounts of protein'), 'protein',
    'Check that you have room for 16 fl oz of cold water plus powder.'),
'B0HNMPQ22V': Guide(
    'For a regular chocolate shake after lifting, this 30-serving plant blend is a bigger commitment than the 15-serving Lemon Ice pack.',
    'Is 30 servings too much for a first purchase?',
    'If you lift twice a week and only make a shake after those sessions, this pack would last 15 weeks. That’s a long time with one flavor. If you’re still experimenting, check for a smaller size and read its own label before committing.',
    'Classic Plus provides 17 g of protein per labeled serving and Lemon Ice provides 19 g. The chocolate pack contains 30 servings versus 15, so compare the cost per serving before judging by the sticker price.',
    'Does a five-source blend give me more protein?',
    'The number of protein sources describes the recipe. The front label gives you the useful number for your meal log, 17 g of protein. If your usual snack already provides what you need, the extra ingredients alone are a weak reason to buy.',
    'Decide whether a full chocolate tub fits',
    (('Count likely uses', 'Think about the last two weeks. How often would you actually have chosen a chocolate shake?'),
     ('Check the exact recipe', 'Match Chocolate and 30 servings. Read the sweetener list and mixing directions on that package, even if you’ve used another Sunwarrior blend.'),
     ('Compare equal quantities', 'Thirty servings at 17 g each gives about 510 g of labeled protein in total. Use the price per 25 g calculator to compare it with a smaller pack.')),
    'For chocolate flavor and texture, favor comments that specify Classic Plus and tell you whether the reviewer used water or a blender with milk.',
    ('/guides/choosing-protein/#cost-per-25g','Calculate cost per 25 g of protein'), 'protein',
    'At two shakes a week, this 30-serving pack would last 15 weeks.'),
'B07176RL5T': Guide(
    'Want to control the sweetness of your morning oats or smoothie? This is the smaller, unsweetened 375 g Warrior Blend.',
    'Should I try 375 g before buying the larger bag?',
    'The small pack gives you 15 labeled servings to see how the blend works in your usual breakfast. The 750 g version we reviewed lists 30. If you’re unsure about texture, the smaller bag leaves you with less unused powder if you change your mind.',
    'Warrior Blend lists 19 g of protein in an unsweetened serving. Classic Plus Chocolate lists 17 g and comes in a 30-serving pack. Choose by how much control you want over flavor and how quickly you expect to finish the bag.',
    'Does unsweetened mean I won’t taste it?',
    'The label tells you about added sweetness. It can’t tell you how the plant blend will taste in plain oats. Try it in a familiar recipe before changing the fruit, spices and liquid all at once.',
    'Compare the two Warrior Blend bags',
    (('Count servings', 'This 375 g bag lists 15 servings. The separate 750 g label lists 30. Divide each price by its own serving count.'),
     ('Check the scoop', 'Dividing 375 g by 15 gives 25 g of powder on average. Look for the actual scoop measure on your package. The protein figure is 19 g.'),
     ('Plan ahead for an early class', 'For a shake, the retailer lists one scoop in 10 fl oz of a beverage. Refrigerate a prepared drink and use it the same day.')),
    'Look for the bag weight in any label photo. Reviews for a 750 g bag can give you recipe ideas, but don’t use them to settle allergen questions for 375 g.',
    ('/reviews/warrior-blend-unflavored/','See the separate 750 g label review'), 'protein',
    'Use the 375 g label when checking ingredients for this smaller bag.'),
'B0F7J5CC4X': Guide(
    'Looking for French Vanilla whey for a quick breakfast? The Amazon listing we checked showed Salted Caramel, so this page is for comparison only.',
    'Should I buy a flavored concentrate for my first shake?',
    'If you prefer to mix powder with plain milk or water and enjoy vanilla, a flavored concentrate may simplify breakfast. If you already use sweetened yogurt or fruit, consider a plain whey first. The current flavor mismatch is a reason to wait on this listing.',
    'The French Vanilla concentrate and unflavored isolate profiles both describe 30 servings. Neither has a confirmed matching offer here. You’ll need the protein grams and full ingredient lists on both packages to judge value.',
    'Which flavor information can I rely on?',
    'Earlier material showed French Vanilla, some descriptions mentioned chocolate, and the Amazon title now says Salted Caramel. Treat those as distinct recipes. A review of the caramel version can’t tell you how the vanilla will work in your smoothie.',
    'Verify French Vanilla before ordering',
    (('Match the selected option', 'Look for French Vanilla in the selector, package photo and cart. Stop if the cart changes to Salted Caramel.'),
     ('Check the milk statement', 'Whey concentrate comes from milk. Avoid it for a milk-protein allergy. Read the vanilla sweetener list separately.'),
     ('Wait for the panel', 'Use the protein grams and serving count from the same package before comparing the cost with an isolate.')),
    'A star rating pooled across chocolate, caramel and vanilla says little about the flavor you want. Look for the selected flavor beside a dated review.',
    ('/comparisons/protein-types/','Compare whey concentrate and other sources'), 'allergy',
    'Wait for a French Vanilla match or compare another milk-based powder.'),
'B01EXHI95S': Guide(
    'For readers who want plain whey in an existing recipe. The Amazon version we found was Strawberry Banana, so there’s no purchase link here.',
    'Is isolate worth paying extra for?',
    'If the reason you’re switching is sweetness, check the ingredients first. “Isolate” describes how the whey is processed. It doesn’t tell you whether a flavored powder has sweeteners. Without a matching plain panel, we can’t justify a premium for this version.',
    'Both whey profiles list 30 servings. The concentrate is flavored and the isolate profile is plain. The current Amazon flavors differ from both profiles, so a price comparison would mix up the products.',
    'What if I’m avoiding milk?',
    'Whey isolate still contains milk protein. If you have a milk-protein allergy, skip both whey profiles. If lactose is your concern, check the specific manufacturer’s lactose information instead of relying on the word “isolate.”',
    'Find a plain isolate for your recipe',
    (('Read the selected flavor', 'Check for Unflavored in the cart. Strawberry Banana has a different recipe and doesn’t answer your question about plain whey.'),
     ('Read beyond the front', 'If you prefer oats without added sweetness, scan the ingredient list for sweeteners as well as flavors.'),
     ('Check the protein line', 'The available retailer numbers disagree. Keep the grams out of your meal log until you have the unflavored panel.')),
    'Look for reviews of unflavored Whey+ mixed into a food you already eat. A positive review of a fruit-flavored shake gives little guidance on plain oatmeal.',
    ('/guides/without-sweeteners/#stevia-free-vs-unsweetened','Distinguish unflavored and unsweetened'), 'allergy',
    'Look for an unflavored panel before comparing the cost of isolates.'),
}
