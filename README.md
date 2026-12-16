# Neutral KICK (Kinetic Inelastic Collision Kernel)

KICK is a module for kinetic plasma-neutral interactions.
It produces gyrokinetic source and sink term for ionization,
charge exchange and recombination, for arbitrary ion, electron
and neutral distribution functions.
The star of the code is the class `Neutrals`, which is used to precompute
and compute the relevant terms.

## Getting Started

### Installing

* Clone this github repo
* Create the build directory and compile the project
```
mkdir build && cd build
cmake -S .. -B .
make -j
```

A debug version is available with the `-DDEBUG=ON` option for cmake,
and the coverage information with the `-DCOVERAGE=ON` option.

### Executing program

Some sample executables will be in the `bin` directory.
For instance:
```
./scan_neutrals # for a scan in neutrals temperature
# or
./compute_neutrals # for one neutral temperature
```
execute a simulation with neutrals, ions and electrons.
For more refined studies, some more fine-grained simulations
are available, like:
```
# ionization
./compute_G_N # for the precomputations
./compute_gyro_iz # for the source terms (ionization)
# charge exchange
./compute_gyro_CX # for charge exchange
```

In the post-process directory you can find a lot of python utils
to plot simulation results. In order to use them, do
```
cd post-process
export PYTHONPATH=$PYTHONPATH:$PWD
```

## Authors

Matthieu Protais

For any usage of this module or of this code in general, please
cite the following article: [DOI: 10.48550](https://doi.org/10.48550/arXiv.2610.15090).

