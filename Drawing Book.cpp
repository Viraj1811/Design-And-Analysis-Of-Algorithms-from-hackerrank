#include <bits/stdc++.h>

using namespace std;

string ltrim(const string &);
string rtrim(const string &);

/*
 * Complete the 'pageCount' function below.
 *
 * The function is expected to return an INTEGER.
 * The function accepts following parameters:
 * 1. INTEGER n
 * 2. INTEGER p
 */

int pageCount(int n, int p) {
    // 1. Calculate turns from the front.
    // Every 2 pages (e.g., 2-3, 4-5) correspond to one turn from the front.
    // So, turns from the front to page p is simply p / 2.
    int turns_from_front = p / 2;

    // 2. Calculate turns from the back.
    // The total number of turns possible in the book is n / 2.
    // Turns from the back is the total turns minus the turns from the front.
    int turns_from_back = (n / 2) - (p / 2);

    // 3. Return the minimum of the two.
    return min(turns_from_front, turns_from_back);
}

int main()
{
    ofstream fout(getenv("OUTPUT_PATH"));

    string n_temp;
    getline(cin, n_temp);

    int n = stoi(ltrim(rtrim(n_temp)));

    string p_temp;
    getline(cin, p_temp);

    int p = stoi(ltrim(rtrim(p_temp)));

    int result = pageCount(n, p);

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
