from ambient.core import AmbientGenerator
a=AmbientGenerator()
for preset in ["rain","forest","ocean","space","city"]:
    info=a.get_preset(preset)
    print(f"{preset}: {info['mood']} - layers: {info['layers']}")
tone=a.generate_tone(440,500)
print(f"\n440Hz tone: {tone['samples']} samples")
noise=a.generate_noise("pink",1000)
print(f"Pink noise: {len(noise)} samples, range [{min(noise):.3f}, {max(noise):.3f}]")
