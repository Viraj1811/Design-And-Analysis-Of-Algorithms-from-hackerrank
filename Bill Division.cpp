#include <iostream>
#include <vector>
// #include <numeric>

// Function to determine if the bill calculation is correct
void bonAppetit(const std::vector<int>& bill, int k, int b) {
    long total_cost = 0;

    // 1. Calculate the total cost of all items
    for (int item_cost : bill) {
        total_cost += item_cost;
    }

    // 2. Calculate the actual cost for Anna by excluding the item she didn't eat
    //    and splitting the rest of the bill in half.
    long b_actual = (total_cost - bill[k]) / 2;

    // 3. Compare the actual cost with the amount Brian charged Anna.
    if (b == b_actual) {
        // If the amounts match, the calculation is correct.
        std::cout << "Bon Appetit" << std::endl;
    } else {
        // Otherwise, calculate and print the refund amount.
        int overcharge = b - b_actual;
        std::cout << overcharge << std::endl;
    }
}

int main() {
    // Read the number of items (n) and the index of the item Anna skipped (k)
    int n, k;
    std::cin >> n >> k;

    // Read the costs of all items into a vector
    std::vector<int> bill(n);
    for (int i = 0; i < n; ++i) {
        std::cin >> bill[i];
    }

    // Read the amount Anna paid
    int b;
    std::cin >> b;

    // Call the function to check the bill
    bonAppetit(bill, k, b);

    return 0;
}
