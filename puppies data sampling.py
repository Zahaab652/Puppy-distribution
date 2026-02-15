import numpy as np
#below is an array that represents the puppies we have in our sample , where 1 represents the puppies with blue eyes and 0 represents the puppies with hazel eyes.

np.random.seed(42)

puppies = np.array([1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1])
#Finding the proportion of puppies with blue eyes in the above array.
#Storing this value in a variable p
p = puppies.mean()
print("Mean : ",p)
print("Standard Deviation ",puppies.std())
print("Variance", puppies.var())

#Using numpy's random choice to simulate 5 draws from the puppies array
np.random.choice(puppies, size=(1,5), replace = True)
np.random.choice(puppies, size=(1,5), replace = True).mean()
#proportion of sample with blue eyes in 0.8
#repeating the above to obtain 10,000 additional properties, where each sample was of size 5 . storing these in a variable called sample_props
print("\nSampling Distribution with size 5\n")
twenty_sample_props = []
for i in range(10000):
    sample = np.random.choice(puppies, 20, replace = True)
    twenty_sample_props.append(sample.mean())

twenty_sample_props = np.array(twenty_sample_props)
print("New Mean", twenty_sample_props.mean())
print("New standard deviation", twenty_sample_props.std())
print("New Variance",twenty_sample_props.var)