#include <bits/stdc++.h>

using namespace std;

/*
 * Complete the 'timeConversion' function below.
 *
 * The function is expected to return a STRING.
 * The function accepts STRING s as parameter.
 */

string timeConversion(string s) {
    // Extract the AM/PM part
    string ampm = s.substr(8, 2);
    // Extract the hour part
    int hours = stoi(s.substr(0, 2));
    // Extract the minutes and seconds part
    string minutes_seconds = s.substr(2, 6);

    if (ampm == "PM") {
        if (hours != 12) {
            hours += 12;
        }
    } else { // ampm == "AM"
        if (hours == 12) {
            hours = 0; // 12 AM (midnight) becomes 00 in 24-hour format
        }
    }

    // Format the hours with leading zero if necessary
    string military_hours = to_string(hours);
    if (hours < 10) {
        military_hours = "0" + military_hours;
    }

    return military_hours + minutes_seconds;
}

int main()
{
    ofstream fout(getenv("OUTPUT_PATH"));

    string s;
    getline(cin, s);

    string result = timeConversion(s);

    fout << result << "\n";

    fout.close();

    return 0;
}
