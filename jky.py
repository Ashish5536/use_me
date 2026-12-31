import torch
x=torch.ones(1, requires_grad=True)
y=5 * (x+1)**2
y.backward()
print(x.grad)
