#include <bits/stdc++.h>

using namespace std;

string ltrim(const string &);
string rtrim(const string &);

/*
 * Complete the 'countingValleys' function below.
 *
 * The function is expected to return an INTEGER.
 * The function accepts following parameters:
 * 1. INTEGER steps
 * 2. STRING path
 */

int countingValleys(int steps, string path) {
    int altitude = 0;       // Current altitude, starting at sea level.
    int valley_count = 0;   // The total number of valleys traversed.

    // Iterate through each step in the path.
    for (char step : path) {
        if (step == 'U') {
            altitude++;
            // A valley is completed only when we step UP to sea level.
            // This means the altitude was -1 before this step and is now 0.
            if (altitude == 0) {
                valley_count++;
            }
        } else { // The step must be 'D'
            altitude--;
        }
    }
    return valley_count;
}

int main()
{
    ofstream fout(getenv("OUTPUT_PATH"));

    string steps_temp;
    getline(cin, steps_temp);

    int steps = stoi(ltrim(rtrim(steps_temp)));

    string path;
    getline(cin, path);

    int result = countingValleys(steps, path);

    fout << result << "\n";

    fout.close();

    return 0;
}

string ltrim(const string &str) {
    string s(str);

    s.erase(
        s.begin(),
        find_if(s.begin(), s.end(), not1(ptr_fun<int, int>(isspace)))
    );

    return s;
}

string rtrim(const string &str) {
    string s(str);

    s.erase(
        find_if(s.rbegin(), s.rend(), not1(ptr_fun<int, int>(isspace))).base(),
        s.end()
    );

    return s;
}
