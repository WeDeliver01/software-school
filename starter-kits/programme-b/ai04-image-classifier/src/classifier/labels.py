"""The six marketplace categories.

The order is alphabetical, which is the order torchvision's ImageFolder uses
for class folders, so index i always means CATEGORIES[i] everywhere: in the
data loaders, the model's outputs, the exported metadata and the API.
"""

CATEGORIES: list[str] = ["books", "clothing", "electronics", "furniture", "kitchenware", "toys"]
NUM_CLASSES = len(CATEGORIES)
