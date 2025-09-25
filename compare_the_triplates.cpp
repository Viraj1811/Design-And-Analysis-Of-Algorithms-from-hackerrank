#include <bits/stdc++.h> // Includes most standard C++ libraries

using namespace std; // Uses the standard namespace to avoid writing std::

// Function declarations for utility functions to trim and split strings
string ltrim(const string &);
string rtrim(const string &);
vector<string> split(const string &);

/*
 * Complete the 'compareTriplets' function below.
 *
 * The function is expected to return an INTEGER_ARRAY.
 * The function accepts following parameters:
 * 1. INTEGER_ARRAY a
 * 2. INTEGER_ARRAY b
 */
vector<int> compareTriplets(vector<int> a, vector<int> b) {
    int alice_score = 0; // Initialize Alice's score to 0
    int bob_score = 0;   // Initialize Bob's score to 0

    // Loop through the three categories (indices 0, 1, 2)
    for (int i = 0; i < 3; ++i) {
        if (a[i] > b[i]) {
            alice_score++; // If Alice's score is higher, increment Alice's total
        } else if (a[i] < b[i]) {
            bob_score++;   // If Bob's score is higher, increment Bob's total
        }
        // If a[i] == b[i], neither person gets a point, so no action is needed
    }

    // Return a vector containing Alice's score and then Bob's score
    return {alice_score, bob_score};
}

int main()
{
    // Create an output file stream to write results,
    // using the environment variable "OUTPUT_PATH" for the file name.
    ofstream fout(getenv("OUTPUT_PATH"));

    // Read Alice's scores from standard input as a single line
    string a_temp_temp;
    getline(cin, a_temp_temp);

    // Trim whitespace from the right and split the string into individual score strings
    vector<string> a_temp = split(rtrim(a_temp_temp));

    // Create an integer vector 'a' of size 3 to store Alice's numerical scores
    vector<int> a(3);

    // Convert string scores to integers and populate vector 'a'
    for (int i = 0; i < 3; i++) {
        int a_item = stoi(a_temp[i]); // stoi converts string to int
        a[i] = a_item;
    }

    // Read Bob's scores, similar to Alice's
    string b_temp_temp;
    getline(cin, b_temp_temp);

    vector<string> b_temp = split(rtrim(b_temp_temp));

    // Create an integer vector 'b' of size 3 to store Bob's numerical scores
    vector<int> b(3);

    // Convert string scores to integers and populate vector 'b'
    for (int i = 0; i < 3; i++) {
        int b_item = stoi(b_temp[i]);
        b[i] = b_item;
    }

    // Call the compareTriplets function with Alice's and Bob's scores
    vector<int> result = compareTriplets(a, b);

    // Write the comparison results to the output file
    for (size_t i = 0; i < result.size(); i++) {
        fout << result[i]; // Write the score

        // Add a space between scores, but not after the last one
        if (i != result.size() - 1) {
            fout << " ";
        }
    }

    fout << "\n"; // Add a newline at the end of the output

    fout.close(); // Close the output file stream

    return 0; // Indicate successful program execution
}

// Function to remove leading whitespace from a string
string ltrim(const string &str) {
    string s(str); // Create a copy of the string

    // Erase characters from the beginning until a non-whitespace character is found
    s.erase(
        s.begin(),
        find_if(s.begin(), s.end(), not1(ptr_fun<int, int>(isspace)))
    );

    return s; // Return the left-trimmed string
}

// Function to remove trailing whitespace from a string
string rtrim(const string &str) {
    string s(str); // Create a copy of the string

    // Erase characters from the end until a non-whitespace character is found (iterating backwards)
    s.erase(
        find_if(s.rbegin(), s.rend(), not1(ptr_fun<int, int>(isspace))).base(), // .base() converts reverse iterator to forward iterator
        s.end()
    );

    return s; // Return the right-trimmed string
}

// Function to split a string by spaces into a vector of strings
vector<string> split(const string &str) {
    vector<string> tokens; // Vector to store the split tokens

    string::size_type start = 0; // Start index for finding substrings
    string::size_type end = 0;   // End index for finding substrings

    // Loop until no more spaces are found
    while ((end = str.find(" ", start)) != string::npos) {
        // Extract the substring between 'start' and 'end' and add it to tokens
        tokens.push_back(str.substr(start, end - start));

        start = end + 1; // Move 'start' to the character after the space
    }

    // Add the last token (or the only token if no spaces were found)
    tokens.push_back(str.substr(start));

    return tokens; // Return the vector of tokens
}
