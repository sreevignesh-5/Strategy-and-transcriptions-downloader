"""Page length: shorter 'news is small' line (round 3)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patchlib import patch, SK
P = SK + "/scripts/tf_model.py"
patch(P, '''        return (f"The news is small ({_exact(wk)} Wikipedia visits a day at the peak; a real trend has "
                f"{_exact(floor['wiki_peak_min'])}+)")''',
      '''        return f"The news is small ({_exact(wk)} Wikipedia visits a day; a real trend has {_exact(floor['wiki_peak_min'])}+)"''', "wk words")
patch(P, '''                 + ", so we tell it as a timeless story and use the news only as the opening")''',
      '''                 + ", so we tell it as a timeless story with the news as the opening")''', "plain tail")
REF = SK + "/references/"
patch(REF + "timing_rules.md", '''the card says "The news is small ... so we tell it as a timeless story and use the news only as the opening";''',
      '''the card says "The news is small ... so we tell it as a timeless story with the news as the opening";''', "rule 7 words")
patch(REF + "timing_rules.md", '''- "Partly. The news is small (Wikipedia visits only about 2x usual), so we tell it as a timeless story and use the news only as the opening." (rule 7)''',
      '''- "Partly. The news is small (Wikipedia visits only about 2x usual), so we tell it as a timeless story with the news as the opening." (rule 7)''', "example words")
patch(REF + "model_card.md", '''"The news is small ... so we tell it as a timeless story and use the news only as the opening"''',
      '''"The news is small ... so we tell it as a timeless story with the news as the opening"''', "model card words")
print("trim done")
