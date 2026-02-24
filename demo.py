from real_datasets import load_dataset
from ucimlrepo import fetch_ucirepo 
import numpy as np  

from SHOGP import SHOGP
from FGPXShapleyL import FGPXShapleyL

# fetch dataset 
energy_efficiency = fetch_ucirepo(id=242) 
  
# data (as pandas dataframes) 
X = energy_efficiency.data.features.values 
# X = X[:, :4] 
y = energy_efficiency.data.targets 
y = y.values[:,0]

from SHOGP import SHOGP

# Initialize SHOGP model
model = SHOGP(X, y)

cov_mat = model.L @ model.L.T
alpha = model.OGP.alpha
sigmas = (np.array([var.numpy() for var in model.OGP.m.kernel.variances])) #model.sigmas

kernel_vectors = model.get_kernel_per_feature(X[0:2,:])
kernel_vectors = np.array(kernel_vectors)

k_self = model.get_self_kernel_per_feature(X[0:2,:])

fgpxl = FGPXShapleyL(alpha,cov_mat, sigmas)
ssv, cov_mat = fgpxl.compute_mean_and_covariance(kernel_vectors, self_kernel=k_self, type="cov")

sv = model.local_Shapley_values(X[:2,:])

import scipy.stats as stats
i = 1
mean = ssv[:,i]
cov = cov_mat[i]

samples = np.random.multivariate_normal(mean, cov, size=1000)
prob_matrix = np.zeros((mean.shape[0], mean.shape[0]))

for i in range(mean.shape[0]):
    for j in range(mean.shape[0]):
        if i != j:
            prob_matrix[i, j] = np.mean(np.abs(samples[:, i]) > np.abs(samples[:, j]))
        else:
            prob_matrix[i, j] = np.nan  # or 0.5 if you prefer

print(prob_matrix)
import matplotlib.pyplot as plt
i=0
# Plot the Shapley values (mean) with their variances (diagonal of covariance matrix)
feature_indices = np.arange(len(ssv[:, i]))
means = ssv[:, i]
variances = np.diag(cov_mat[i])
std_devs = np.sqrt(variances)

plt.figure(figsize=(8, 5))
plt.bar(feature_indices, means, yerr=std_devs, capsize=5, alpha=0.7)
plt.xlabel('Feature Index')
plt.ylabel('Shapley Value')
plt.title('Shapley Values with Variance')
plt.xticks(feature_indices)
plt.tight_layout()
plt.show()

print(ssv)