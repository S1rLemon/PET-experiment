# Positron Emission Tomography (PET) Reconstruction

This project reconstructs 2D Positron Emission Tomography (PET) images from experimental coincidence count data using **filtered back projection**.

The pipeline processes raw scan measurements into a sinogram, applies frequency-domain reconstruction filters, and compares the resulting reconstructed images across different noise–resolution trade-offs.

The data for this was collected as part of my university physics experiment.

## Background

Positron Emission Tomography works by detecting pairs of gamma rays emitted in opposite directions when a positron annihilates with an electron. By recording coincidence events at many angles, a sinogram is built up which can then be reconstructed into a 2D image of the source distribution using the inverse Radon transform, which is the same mathematical principle used in medical PET and CT scanners.

## Overview

This project processes coincidence count data acquired from a PET scanner and reconstructs a 2D image of the scanned object using the inverse Radon transform. The experiment involved scanning an object across a range of angles and linear positions, recording gamma-ray coincidence events at each position.

The data was collected on **29 August – 3 September 2024**, covering:
- Rotation angles from **0° to 222°** in 6° steps
- Linear positions from **0 mm to 140 mm**
- ~1370 total measurement points

## Files

| File | Description |
|------|-------------|
| `main.py` | Entry point - prompts the user to select a filter and runs the reconstruction |
| `PET.py` | Core library containing the `pet_rebuild` function and a local implementation of the inverse Radon transform |
| `PET_Data.txt` | Raw coincidence count data collected during the experiment |

`PET_Data.txt` is a comma/tab-separated file with the following columns:

```
# Time,    Rotation (deg),    Linear (mm),    Coincidences
29/08/2024 2:41:34 PM,    0.00,    0.00,    2798
...
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sahilneela/pet-image-reconstruction.git
cd pet-image-reconstruction
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script and select a filter when prompted:

```bash
# Run file
python3 main.py
```

You will be presented with a menu:

```
Select which filter to apply to the data.

    1. none
    2. Ram-Lak
    3. Shepp-Logan
    4. Cosine
    5. Hamming
    6. Hann
```

The program will then display:
1. A **sinogram :**  a 2D plot of coincidence counts as a function of angle and linear position
2. A **reconstructed image :**  the filtered back projection result

### Sinogram

![Sinogram](output/Sinogram.png)

## Filters

The reconstruction uses filtered back projection (FBP) in the frequency domain. The available filters offer different trade-offs between sharpness and noise suppression:

| Filter | Description |
|--------|-------------|
| None | Back projection with no frequency filtering - blurry but preserves all signal |
| Ram-Lak (Ramp) | Pure ramp filter; sharpest reconstruction but amplifies high-frequency noise |
| Shepp-Logan | Ramp filter attenuated by a sinc function; reduces ringing artefacts |
| Cosine | Ramp filter multiplied by a cosine window; smoother than Shepp-Logan |
| Hamming | Applies a Hamming window; good noise suppression with moderate blurring |
| Hann | Applies a Hann window; strongest noise suppression, softest edges |

### Reconstruction Results

| No Filter | Ram-Lak |
|:---------:|:-------:|
| ![None](output/Reconstruction_none.png) | ![Ram-Lak](output/Reconstruction_ramp.png) |

| Shepp-Logan | Cosine |
|:-----------:|:------:|
| ![Shepp-Logan](output/Reconstruction_shepp_logan.png) | ![Cosine](output/Reconstruction_cosine.png) |

| Hamming | Hann |
|:-------:|:----:|
| ![Hamming](output/Reconstruction_hamming.png) | ![Hann](output/Reconstruction_Hann.png) |
