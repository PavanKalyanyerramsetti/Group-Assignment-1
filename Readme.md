# Fermat Near Miss Finder (Python Version 2)

## Overview
This implementation explores near misses of Fermat's Last Theorem in a **Pythonic style**. It leverages modular functions, clean iteration, and candidate selection for performance and readability.

## Getting Started
1. Clone the repository (or download files directly):  
   ```bash
   git clone https://github.com/PavanKalyanyerramsetti/Group-Assignment-1
   cd Group-Assignment-1
   ```
2. Ensure the file `fermat_near_miss.py` is in your working directory.

## Running the Program
Execute with Python 3:
```bash
python fermat_near_miss.py
```
You will be prompted to enter:
- Exponent n (integer, 3 ≤ n ≤ 11)
- Upper bound k (integer, k > 10)


## Design Highlights
- Core logic encapsulated in `find_near_misses()` helper function.
- Compares z and z+1 for closest match.
- Uses Python's arbitrary precision integers.
- Floating-point operations limited to relative miss calculation.

## Limitations
- Computational complexity O(k^2), so runtime increases with k.
- Not parallelized; intended for educational/demo purposes.

## Authors
- Pavan Kalyan Yerramsetti
- Samba Siva Rao Komerisetti
