#!/bin/bash

set -e


echo "Working directory: $(pwd)"

echo "Checking reference files:"
ls -lh ../../tests/reference/

echo "Launching executable..."
./regression_test
echo "Executable finished successfully."

if ! cmp -s G_N_in.bin ../../tests/reference/G_N_in.bin; then
    echo "G_N_in not matching"
    exit 1
fi

if ! cmp -s G_N_sc.bin ../../tests/reference/G_N_sc.bin; then
    echo "G_N_sc not matching"
    exit 1
fi

if ! cmp -s G_N_ej.bin ../../tests/reference/G_N_ej.bin; then
    echo "G_N_ej not matching"
    exit 1
fi

if ! cmp -s phi_0_r_0_theta_0/S_e.bin ../../tests/reference/phi_0_r_0_theta_0/S_e.bin; then
    echo "S_e not matching"
    exit 1
fi
if ! cmp -s phi_1_r_0_theta_0/S_e.bin ../../tests/reference/phi_1_r_0_theta_0/S_e.bin; then
    echo "S_e not matching"
    exit 1
fi

if ! cmp -s phi_0_r_0_theta_0/S_i.bin ../../tests/reference/phi_0_r_0_theta_0/S_i.bin; then
    echo "S_i not matching"
    exit 1
fi
if ! cmp -s phi_1_r_0_theta_0/S_i.bin ../../tests/reference/phi_1_r_0_theta_0/S_i.bin; then
    echo "S_i not matching"
    exit 1
fi

echo "REGRESSION TEST PASSED"

