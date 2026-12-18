"""GSC-led contextual links; dose content is owned by content_gap_refresh."""
def apply(pages):
    for path in ['/start-here/', '/products/legion-creatine-unflavored/', '/products/sunwarrior-creatine-unflavored/']:
        pages[path] = pages[path].replace('</main>', '<p class="note">Before comparing serving sizes, read <a href="/guides/creatine-basics/#creatine-dosage">creatine dosage questions: label grams, combined products and research regimens</a>.</p></main>')
