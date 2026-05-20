import os
import random
import shutil
from itertools import islice

outputFolderPath = "D:/Projects/LiveGuard/Dataset/SplitData"
inputFolderPath = "D:/Projects/LiveGuard/Dataset/Data"
splitRatio = {"train":0.7, "val":0.2, "test":0.1}

try:
    shutil.rmtree(outputFolderPath)
    print("Removed Directory")
except OSError as e:
    os.mkdir(outputFolderPath)

#Directories to create

#Training
os.makedirs(f"{outputFolderPath}/train/images", exist_ok=True)
os.makedirs(f"{outputFolderPath}/train/labels", exist_ok=True)

#Validation
os.makedirs(f"{outputFolderPath}/val/images", exist_ok=True)
os.makedirs(f"{outputFolderPath}/val/labels", exist_ok=True)

#Testing
os.makedirs(f"{outputFolderPath}/test/images", exist_ok=True)
os.makedirs(f"{outputFolderPath}/test/labels", exist_ok=True)

#Get the names
listNames = os.listdir(inputFolderPath)
uniqueNames=[]
for name in listNames:
    uniqueNames.append(name.split('.')[0])
uniqueNames=list(set(uniqueNames))




#Shuffle
random.shuffle(uniqueNames)


#Find the number of images for each folder
lenData = len(uniqueNames)
lenTrain = int(lenData*splitRatio['train'])
lenVal = int(lenData*splitRatio['val'])
lenTest = int(lenData*splitRatio['test'])

#Put remaining images in training
if lenData!=lenTrain+lenTest+lenVal:
    remaining =lenData-(lenTrain+lenTest+lenVal)
    lenTrain+=remaining
print(f"Total Images: {lenData}\nSplit: {lenTrain} {lenVal} {lenTest}")

#Split the list
lenToSplit = [lenTrain, lenVal, lenTest]
Input = iter(uniqueNames)
Output = [list(islice(Input, elem)) for elem in lenToSplit]
print(f"Total Labels: {lenData}\nSplit: {len(Output[0])} {len(Output[1])} {len(Output[2])}")

#Copy the files

sequence = ['train', 'val', 'test']
for i,out in enumerate(Output):
    for filename in out:
        if os.path.exists(f"{inputFolderPath}/{filename}.jpg"):
            shutil.copy(f"{inputFolderPath}/{filename}.jpg",f"{outputFolderPath}/{sequence[i]}/images/{filename}.jpg")
        else:
            if os.path.exists(f"{inputFolderPath}/{filename}.txt"):
                os.remove(f"{inputFolderPath}/{filename}.txt")
        if os.path.exists(f"{inputFolderPath}/{filename}.txt"):
            shutil.copy(f"{inputFolderPath}/{filename}.txt",f"{outputFolderPath}/{sequence[i]}/labels/{filename}.txt")
        else:
            if os.path.exists(f"{inputFolderPath}/{filename}.jpg"):
                os.remove(f"{outputFolderPath}/{sequence[i]}/images/{filename}.jpg")
print("Split process completed")

#Creating data.yaml file
classes = ['fake', 'real']
dataYaml = f'path: D:\Projects\LiveGuard\Dataset\SplitData\n\
train: train/images\n\
val: val/images\n\
test: test/images\n\
\n\
nc: {len(classes)}\n\
names = {classes}'


f = open(f"{outputFolderPath}/data.yaml", "a")
f.write(dataYaml)
f.close()

print("Data.yml file created.....")