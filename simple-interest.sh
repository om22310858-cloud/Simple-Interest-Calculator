#!/bin/bash

# Simple Interest Calculator
# Formula: Simple Interest = (P × R × T) / 100

echo "================================="
echo "  SIMPLE INTEREST CALCULATOR"
echo "================================="

# Get user input
read -p "Enter Principal amount: " principal
read -p "Enter Rate of interest (per year): " rate
read -p "Enter Time period (in years): " time

# Calculate simple interest
interest=$(echo "scale=2; ($principal * $rate * $time) / 100" | bc)

# Calculate total amount
total=$(echo "scale=2; $principal + $interest" | bc)

# Display results
echo ""
echo "================================="
echo "           RESULTS"
echo "================================="
echo "Principal Amount: $principal"
echo "Rate of Interest: $rate%"
echo "Time Period: $time years"
echo "---------------------------------"
echo "Simple Interest: $interest"
echo "Total Amount: $total"
echo "================================="
