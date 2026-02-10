"""Ambient Sound Engine"""
import math,random,json,struct

class AmbientGenerator:
    PRESETS={
        "rain":{"base_freq":200,"noise":"pink","layers":["drops","thunder","wind"],
                "mood":"calm","intensity_range":[0.3,0.8]},
        "forest":{"base_freq":800,"noise":"brown","layers":["birds","wind","creek"],
                  "mood":"peaceful","intensity_range":[0.2,0.5]},
        "ocean":{"base_freq":100,"noise":"brown","layers":["waves","seagulls","wind"],
                 "mood":"meditative","intensity_range":[0.4,0.9]},
        "space":{"base_freq":60,"noise":"white","layers":["drone","pulse","static"],
                 "mood":"ethereal","intensity_range":[0.1,0.4]},
        "city":{"base_freq":300,"noise":"pink","layers":["traffic","voices","sirens"],
                "mood":"energetic","intensity_range":[0.5,0.9]},
    }
    
    def get_preset(self,name):
        return self.PRESETS.get(name,{})
    
    def generate_tone(self,freq,duration_ms=1000,amplitude=0.5,sample_rate=44100):
        """Generate a pure sine tone"""
        num_samples=int(sample_rate*duration_ms/1000)
        samples=[]
        for i in range(num_samples):
            t=i/sample_rate
            sample=amplitude*math.sin(2*math.pi*freq*t)
            samples.append(round(sample,6))
        return {"frequency":freq,"duration_ms":duration_ms,"samples":len(samples),
                "peak_amplitude":amplitude}
    
    def generate_noise(self,noise_type="white",num_samples=1000):
        """Generate noise samples"""
        if noise_type=="white":
            return [round(random.uniform(-1,1),4) for _ in range(num_samples)]
        elif noise_type=="pink":
            # Simple pink noise approximation
            b=[0]*7
            samples=[]
            for _ in range(num_samples):
                white=random.uniform(-1,1)
                b[0]=0.99886*b[0]+white*0.0555179
                b[1]=0.99332*b[1]+white*0.0750759
                b[2]=0.96900*b[2]+white*0.1538520
                pink=(b[0]+b[1]+b[2]+white*0.5362)/4
                samples.append(round(max(-1,min(1,pink)),4))
            return samples
        return [0]*num_samples
    
    def mix_layers(self,layers,volumes):
        return {"layers":layers,"volumes":volumes,"output":"mixed_audio",
                "note":"Actual mixing requires numpy/scipy"}
