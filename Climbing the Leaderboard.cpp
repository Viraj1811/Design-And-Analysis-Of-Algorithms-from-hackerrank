#include <bits/stdc++.h>

using namespace std;

string ltrim(const string &);
string rtrim(const string &);
vector<string> split(const string &);

/*
 * Complete the 'climbingLeaderboard' function below.
 *
 * The function is expected to return an INTEGER_ARRAY.
 * The function accepts following parameters:
 * 1. INTEGER_ARRAY ranked
 * 2. INTEGER_ARRAY player
 */

vector<int> climbingLeaderboard(vector<int> ranked, vector<int> player) {
    // Step 1: Remove duplicate scores from the leaderboard to create a list of unique ranks.
    // 'unique' moves duplicates to the end and returns an iterator to the new logical end.
    // 'erase' then removes the elements from that iterator to the actual end.
    ranked.erase(unique(ranked.begin(), ranked.end()), ranked.end());

    int n = ranked.size();
    int m = player.size();
    vector<int> result;
    result.reserve(m); // Pre-allocate memory for efficiency.

    // Pointer for the ranked list, starting from the lowest score (end of the vector).
    int rank_idx = n - 1;

    // Step 2: Iterate through the player's scores (which are in ascending order).
    for (int player_score : player) {
        // Step 3: Move the rank_idx pointer up the leaderboard (to lower indices) as long as
        // the player's score is greater than or equal to the score at the current rank.
        while (rank_idx >= 0 && player_score >= ranked[rank_idx]) {
            rank_idx--;
        }

        // Step 4: The player's rank is one position below the current rank_idx.
        // The rank at index rank_idx is (rank_idx + 1).
        // So the player's rank is (rank_idx + 1) + 1 = rank_idx + 2.
        // This holds even if rank_idx is -1 (score is #1), as -1 + 2 = 1.
        result.push_back(rank_idx + 2);
    }

    return result;
}


int main()
{
    ofstream fout(getenv("OUTPUT_PATH"));

    string ranked_count_temp;
    getline(cin, ranked_count_temp);

    int ranked_count = stoi(ltrim(rtrim(ranked_count_temp)));

    string ranked_temp_temp;
    getline(cin, ranked_temp_temp);

    vector<string> ranked_temp = split(rtrim(ranked_temp_temp));

    vector<int> ranked(ranked_count);

    for (int i = 0; i < ranked_count; i++) {
        int ranked_item = stoi(ranked_temp[i]);

        ranked[i] = ranked_item;
    }

    string player_count_temp;
    getline(cin, player_count_temp);

    int player_count = stoi(ltrim(rtrim(player_count_temp)));

    string player_temp_temp;
    getline(cin, player_temp_temp);

    vector<string> player_temp = split(rtrim(player_temp_temp));

    vector<int> player(player_count);

    for (int i = 0; i < player_count; i++) {
        int player_item = stoi(player_temp[i]);

        player[i] = player_item;
    }

    vector<int> result = climbingLeaderboard(ranked, player);

    for (size_t i = 0; i < result.size(); i++) {
        fout << result[i];

        if (i != result.size() - 1) {
            fout << "\n";
        }
    }

    fout << "\n";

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

vector<string> split(const string &str) {
    vector<string> tokens;

    string::size_type start = 0;
    string::size_type end = 0;

    while ((end = str.find(" ", start)) != string::npos) {
        tokens.push_back(str.substr(start, end - start));

        start = end + 1;
    }

    tokens.push_back(str.substr(start));

    return tokens;
}
