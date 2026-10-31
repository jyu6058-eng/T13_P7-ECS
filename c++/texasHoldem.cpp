/* File Name: texasHoldem.cpp
*
* Texas Hold'em for 2-5 players sharing one computer. Cards are drawn in the
* same "graphical" way as twoCards.cpp. Before each turn the screen is
* scrolled with many blank lines so players can't see each other's cards.
*
* Card numbers 0-51:  rank = card / 4  (0 = 2 ... 12 = Ace)
*                     suit = card % 4  (c, d, h, s)
*
* Author Name : Justin Yu
*/
#include <iostream>
#include <string>
#include <cstdlib>
#include <ctime>
#include <vector>
#include <limits>
#include <algorithm>
using namespace std;

const string RANKS = "23456789TJQKA";
const string SUITS = "cdhs";
const int MAX_PLAYERS = 5;
const int START_CHIPS = 1000;
const int SMALL_BLIND = 10;
const int BIG_BLIND = 20;
const int BLANK_LINES = 60;               // lines printed to hide the screen
const long long CATEGORY_SIZE = 371293;   // 13^5, used by the hand scores

// The 5 middle rows of each card's picture, indexed by rank
const string PIPS[13][5] = {
    {"     *     ", "           ", "           ", "           ", "     *     "},  // 2
    {"     *     ", "           ", "     *     ", "           ", "     *     "},  // 3
    {"   *   *   ", "           ", "           ", "           ", "   *   *   "},  // 4
    {"   *   *   ", "           ", "     *     ", "           ", "   *   *   "},  // 5
    {"   *   *   ", "           ", "   *   *   ", "           ", "   *   *   "},  // 6
    {"   *   *   ", "           ", "   * * *   ", "           ", "   *   *   "},  // 7
    {"   *   *   ", "   *   *   ", "           ", "   *   *   ", "   *   *   "},  // 8
    {"   *   *   ", "   *   *   ", "     *     ", "   *   *   ", "   *   *   "},  // 9
    {"   * * *   ", "   *   *   ", "           ", "   *   *   ", "   * * *   "},  // T
    {"           ", "   O   O   ", "     >     ", "   \\___/   ", "           "},  // J
    {"           ", "   O   O   ", "     >     ", "   \\___/   ", "           "},  // Q
    {"           ", "   O   O   ", "     >     ", "   \\___/   ", "           "},  // K
    {"           ", "           ", "     *     ", "           ", "           "}   // A
};

const string HAND_NAMES[9] = {
    "High Card", "One Pair", "Two Pair", "Three of a Kind", "Straight",
    "Flush", "Full House", "Four of a Kind", "Straight Flush"
};

int numPlayers;
int chips[MAX_PLAYERS];
int bet[MAX_PLAYERS];       // chips put in during the current betting round
int total[MAX_PLAYERS];     // chips put in during the whole hand
bool folded[MAX_PLAYERS];   // folded, or not playing this hand (broke)
int dealer;

string name(int p) {
    return "Player " + to_string(p + 1);
}

int pot() {
    int sum = 0;
    for (int p = 0; p < numPlayers; p++) sum += total[p];
    return sum;
}

// ---------------------------------------------------------------- input

int readInt(int lo, int hi) {
    int x;
    while (!(cin >> x) || x < lo || x > hi) {
        if (cin.eof()) exit(0);
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        cout << "Please enter a number from " << lo << " to " << hi << ": ";
    }
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
    return x;
}

void waitEnter() {
    string line;
    if (!getline(cin, line)) exit(0);
}

// Scrolls everything off the screen so the next player can't see it
void hideScreen() {
    for (int i = 0; i < BLANK_LINES; i++) cout << endl;
}

// ---------------------------------------------------------------- drawing

// Returns line 0-8 of a card's picture. card = -1 draws a face-down card.
string cardLine(int card, int line) {
    if (line == 0 || line == 8) return " ----------- ";
    if (card < 0) return "|///////////|";

    string label = string(1, RANKS[card / 4]) + SUITS[card % 4];
    if (line == 1 || line == 7) return "|" + label + "       " + label + "|";
    return "|" + PIPS[card / 4][line - 2] + "|";
}

// Prints a row of cards side by side
void showCards(const vector<int>& cards) {
    if (cards.empty()) {
        cout << "   (no cards yet)" << endl;
        return;
    }
    for (int line = 0; line < 9; line++) {
        for (int c : cards) cout << cardLine(c, line) << " ";
        cout << endl;
    }
}

// The table as seen by one player: everyone's chips, the board, and the
// viewer's own cards.
void showTable(int viewer, const vector<int>& board, const vector<int> hands[]) {
    cout << "\n=================== TABLE ===================" << endl;
    for (int p = 0; p < numPlayers; p++) {
        cout << name(p) << (p == dealer ? " (dealer)" : "") << ": "
             << chips[p] << " chips";
        if (chips[p] == 0 && total[p] == 0) cout << "  [OUT]";
        else if (folded[p])                 cout << "  [FOLDED]";
        else if (chips[p] == 0)             cout << "  [ALL-IN]";
        if (bet[p] > 0) cout << "  (bet " << bet[p] << " this round)";
        cout << endl;
    }
    cout << "\nBoard        (pot: " << pot() << ")" << endl;
    showCards(board);
    cout << "\n" << name(viewer) << ", your cards:" << endl;
    showCards(hands[viewer]);
}

// ------------------------------------------------------- hand evaluation

// Scores exactly 5 cards. A bigger score is a better hand.
// score = category, followed by 5 base-13 "tie breaker" digits.
long long score5(const int hand[5]) {
    int count[13] = {0};
    bool flush = true;
    for (int i = 0; i < 5; i++) {
        count[hand[i] / 4]++;
        if (hand[i] % 4 != hand[0] % 4) flush = false;
    }

    // Ranks ordered by how often they appear, then high to low
    vector<int> order;
    for (int n = 4; n >= 1; n--)
        for (int r = 12; r >= 0; r--)
            if (count[r] == n) order.push_back(r);

    bool straight = false;
    int straightHigh = 0;
    if (order.size() == 5) {
        if (order[0] - order[4] == 4) {
            straight = true;
            straightHigh = order[0];
        } else if (order[0] == 12 && order[1] == 3) {   // A-2-3-4-5
            straight = true;
            straightHigh = 3;
        }
    }

    int category;
    if (straight && flush)                               category = 8;
    else if (count[order[0]] == 4)                       category = 7;
    else if (count[order[0]] == 3 && count[order[1]] == 2) category = 6;
    else if (flush)                                      category = 5;
    else if (straight)                                   category = 4;
    else if (count[order[0]] == 3)                       category = 3;
    else if (count[order[0]] == 2 && count[order[1]] == 2) category = 2;
    else if (count[order[0]] == 2)                       category = 1;
    else                                                 category = 0;

    if (straight) order.assign(1, straightHigh);

    long long score = category;
    for (int i = 0; i < 5; i++)
        score = score * 13 + (i < (int)order.size() ? order[i] : 0);
    return score;
}

// Best 5-card score out of 5-7 cards (tries every 5-card combination)
long long bestScore(const vector<int>& cards) {
    int n = cards.size();
    long long best = -1;
    for (int mask = 0; mask < (1 << n); mask++) {
        int hand[5], k = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) {
                if (k < 5) hand[k] = cards[i];
                k++;
            }
        }
        if (k == 5) {
            long long s = score5(hand);
            if (s > best) best = s;
        }
    }
    return best;
}

vector<int> combine(const vector<int>& hole, const vector<int>& board) {
    vector<int> all = hole;
    all.insert(all.end(), board.begin(), board.end());
    return all;
}

// --------------------------------------------------------------- betting

// Moves chips from a player's stack into the pot (all-in if short)
void putChips(int p, int amount) {
    if (amount > chips[p]) amount = chips[p];
    chips[p] -= amount;
    bet[p] += amount;
    total[p] += amount;
}

int highestBet() {
    int high = 0;
    for (int p = 0; p < numPlayers; p++) high = max(high, bet[p]);
    return high;
}

int playersLeft() {
    int n = 0;
    for (int p = 0; p < numPlayers; p++) if (!folded[p]) n++;
    return n;
}

// Next player after p who is still in the hand
int nextInHand(int p) {
    do {
        p = (p + 1) % numPlayers;
    } while (folded[p]);
    return p;
}

// Plays one betting round, starting with player "first". The round's actions
// are added to "log". Stops early if everyone but one player folds.
void bettingRound(int first, const vector<int>& board, const vector<int> hands[],
                  string& log) {
    bool acted[MAX_PLAYERS] = {false};   // acted since the last raise
    int p = first;

    while (playersLeft() > 1) {
        int currentBet = highestBet();

        // Is anyone who can still bet waiting to act or to match the bet?
        bool pending = false;
        for (int i = 0; i < numPlayers; i++)
            if (!folded[i] && chips[i] > 0 && (!acted[i] || bet[i] < currentBet))
                pending = true;
        if (!pending) break;

        if (folded[p] || chips[p] == 0 || (acted[p] && bet[p] >= currentBet)) {
            p = (p + 1) % numPlayers;
            continue;
        }

        int toCall = currentBet - bet[p];

        // Does anyone else still have chips to respond with?
        bool opponents = false;
        for (int i = 0; i < numPlayers; i++)
            if (i != p && !folded[i] && chips[i] > 0) opponents = true;
        if (!opponents && toCall == 0) {    // nothing to check against
            acted[p] = true;
            continue;
        }

        int maxRaise = chips[p] - toCall;
        bool canRaise = maxRaise > 0 && opponents;
        int callAmount = min(toCall, chips[p]);

        // Hand the keyboard over, then reveal only this player's cards
        cout << log;
        cout << "\n" << name(p) << "'s turn. Everyone else look away!" << endl;
        cout << "Press Enter when " << name(p) << " is ready...";
        waitEnter();

        showTable(p, board, hands);
        cout << "\nYour move:" << endl;
        if (toCall == 0) cout << "  1) Check" << endl;
        else             cout << "  1) Call " << callAmount << endl;
        if (canRaise)    cout << "  2) Raise" << endl;
        if (toCall > 0)  cout << "  3) Fold" << endl;
        cout << "Choice: ";

        int choice = readInt(1, 3);
        while ((choice == 2 && !canRaise) || (choice == 3 && toCall == 0)) {
            cout << "That option isn't available. Choice: ";
            choice = readInt(1, 3);
        }

        if (choice == 3) {
            folded[p] = true;
            log += ">> " + name(p) + " folds.\n";
        } else if (choice == 1) {
            putChips(p, toCall);
            if (toCall == 0) log += ">> " + name(p) + " checks.\n";
            else log += ">> " + name(p) + " calls " + to_string(callAmount) + ".\n";
            acted[p] = true;
        } else {
            int minRaise = min(BIG_BLIND, maxRaise);
            cout << "Raise by how much? (" << minRaise << "-" << maxRaise << "): ";
            int raiseBy = readInt(minRaise, maxRaise);
            putChips(p, toCall + raiseBy);
            log += ">> " + name(p) + " raises by " + to_string(raiseBy) + ".\n";
            for (int i = 0; i < numPlayers; i++) acted[i] = false;
            acted[p] = true;
        }

        hideScreen();
        p = (p + 1) % numPlayers;
    }
}

// ------------------------------------------------------------------ game

// Splits the chips in the pot into a main pot and side pots (made when a
// player is all-in) and gives each one to its best eligible hand.
void awardPots(const vector<int>& board, const vector<int> hands[]) {
    long long score[MAX_PLAYERS] = {0};
    bool showdown = playersLeft() > 1;

    if (showdown) {
        cout << "\n================= SHOWDOWN =================" << endl;
        cout << "Board:" << endl;
        showCards(board);
        for (int p = 0; p < numPlayers; p++) {
            if (folded[p]) continue;
            score[p] = bestScore(combine(hands[p], board));
            cout << "\n" << name(p) << ":" << endl;
            showCards(hands[p]);
            cout << name(p) << " has: " << HAND_NAMES[score[p] / CATEGORY_SIZE] << endl;
        }
        cout << endl;
    }

    // Every distinct amount a player put in is the top of one pot
    vector<int> levels;
    for (int p = 0; p < numPlayers; p++)
        if (total[p] > 0) levels.push_back(total[p]);
    sort(levels.begin(), levels.end());
    levels.erase(unique(levels.begin(), levels.end()), levels.end());

    int prev = 0, carry = 0;
    bool firstPot = true;
    for (int level : levels) {
        int slice = carry;
        carry = 0;
        for (int p = 0; p < numPlayers; p++)
            slice += min(total[p], level) - min(total[p], prev);
        prev = level;

        // Players still in the hand who covered this level
        vector<int> winners;
        long long best = -1;
        for (int p = 0; p < numPlayers; p++) {
            if (folded[p] || total[p] < level) continue;
            if (score[p] > best) {
                best = score[p];
                winners.clear();
            }
            if (score[p] == best) winners.push_back(p);
        }
        if (winners.empty()) {      // only folded players paid into this one
            carry = slice;
            continue;
        }

        int share = slice / winners.size();
        int extra = slice - share * winners.size();
        for (size_t i = 0; i < winners.size(); i++)
            chips[winners[i]] += share + (i == 0 ? extra : 0);

        string label = firstPot ? "Main pot" : "Side pot";
        if (!showdown) label = "Pot";
        firstPot = false;
        cout << label << " (" << slice << "): ";
        for (size_t i = 0; i < winners.size(); i++)
            cout << (i ? " and " : "") << name(winners[i]);
        cout << (winners.size() > 1 ? " split it." : " wins!") << endl;
    }
}

void playHand() {
    // Skip over players with no chips left
    while (chips[dealer] <= 0) dealer = (dealer + 1) % numPlayers;

    // Shuffle a fresh deck
    int deck[52];
    for (int i = 0; i < 52; i++) deck[i] = i;
    for (int i = 51; i > 0; i--) {
        int j = rand() % (i + 1);
        swap(deck[i], deck[j]);
    }
    int top = 0;

    vector<int> hands[MAX_PLAYERS], board;
    for (int p = 0; p < numPlayers; p++) {
        bet[p] = total[p] = 0;
        folded[p] = (chips[p] <= 0);
    }
    for (int i = 0; i < 2; i++)
        for (int p = 0; p < numPlayers; p++)
            if (!folded[p]) hands[p].push_back(deck[top++]);

    // Heads-up, the dealer posts the small blind; otherwise it's the next player
    int sb = (playersLeft() == 2) ? dealer : nextInHand(dealer);
    int bb = nextInHand(sb);
    putChips(sb, SMALL_BLIND);
    putChips(bb, BIG_BLIND);
    cout << name(dealer) << " is the dealer." << endl;
    cout << name(sb) << " posts the small blind (" << SMALL_BLIND << "), "
         << name(bb) << " posts the big blind (" << BIG_BLIND << ")." << endl;

    const string STREETS[4] = {"PRE-FLOP", "FLOP", "TURN", "RIVER"};

    for (int street = 0; street < 4 && playersLeft() > 1; street++) {
        if (street == 1) {
            for (int i = 0; i < 3; i++) board.push_back(deck[top++]);
        } else if (street > 1) {
            board.push_back(deck[top++]);
        }
        for (int p = 0; p < numPlayers; p++) bet[p] = 0;
        if (street == 0) {          // the blinds count as the first bets
            bet[sb] = min(SMALL_BLIND, total[sb]);
            bet[bb] = min(BIG_BLIND, total[bb]);
        }

        string log = "\n------------------ " + STREETS[street] + " ------------------\n";

        // Before the flop the player after the big blind starts; after it,
        // the first player after the dealer does
        int first = (street == 0) ? nextInHand(bb) : nextInHand(dealer);
        bettingRound(first, board, hands, log);

        cout << log;
        if (street > 0 && playersLeft() > 1) {
            cout << "\nBoard:" << endl;
            showCards(board);
        }
    }

    awardPots(board, hands);
}

int main() {
    srand(time(0));

    cout << "Welcome to Texas Hold'em!" << endl;
    cout << "How many players (2-5)? ";
    numPlayers = readInt(2, MAX_PLAYERS);
    for (int p = 0; p < numPlayers; p++) chips[p] = START_CHIPS;

    cout << "Each player starts with " << START_CHIPS << " chips." << endl;
    cout << "Blinds are " << SMALL_BLIND << "/" << BIG_BLIND << "." << endl;
    cout << "Players take turns at the keyboard. The screen is cleared after" << endl;
    cout << "every turn, so only look when it is your turn!" << endl;

    dealer = 0;
    int handNum = 1;
    while (true) {
        int alive = 0;
        for (int p = 0; p < numPlayers; p++) if (chips[p] > 0) alive++;
        if (alive < 2) break;

        cout << "\n################ HAND " << handNum << " ################" << endl;
        playHand();
        dealer = (dealer + 1) % numPlayers;
        handNum++;

        cout << "\nChips:";
        for (int p = 0; p < numPlayers; p++) {
            cout << "  " << name(p) << " = " << chips[p];
            if (chips[p] == 0) cout << " (out)";
            cout << (p < numPlayers - 1 ? "," : "");
        }
        cout << endl;

        alive = 0;
        for (int p = 0; p < numPlayers; p++) if (chips[p] > 0) alive++;
        if (alive < 2) break;

        cout << "Play another hand? (1 = yes, 0 = no): ";
        if (readInt(0, 1) == 0) break;
        hideScreen();
    }

    cout << "\nFinal chips:" << endl;
    int leader = 0;
    for (int p = 0; p < numPlayers; p++) {
        cout << "  " << name(p) << ": " << chips[p] << endl;
        if (chips[p] > chips[leader]) leader = p;
    }

    int alive = 0;
    for (int p = 0; p < numPlayers; p++) if (chips[p] > 0) alive++;
    if (alive == 1) cout << name(leader) << " has all the chips. You win!" << endl;
    else            cout << "Thanks for playing!" << endl;

    return 0;
}
