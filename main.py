import os, shutil
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),"PREDICTED.json")
os.makedirs("/output",exist_ok=True)
shutil.copy(src,"/output/PREDICTED.json")
print("copied PREDICTED.json to /output")
