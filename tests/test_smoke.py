import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from closuregap_jarvis import ClosureGapModel, composition_features

root = Path(__file__).resolve().parents[1]
model = ClosureGapModel.train_csv(root / "examples" / "jarvis_bandgap_sample.csv", epochs=80)
pred = model.predict("Si")
assert pred["predicted_bandgap"] >= 0.0
assert len(composition_features("GaAs")) == 8
print("jarvis smoke ok")
