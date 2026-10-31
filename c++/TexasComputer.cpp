/* File Name: texasHoldem.cpp
*
* Heads-up Texas Hold'em: you vs. the computer. Cards are drawn in the
* same "graphical" way as twoCards.cpp.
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
using namespace std;

const string RANKS = "23456789TJQKA";
const string SUITS = "cdhs";
const int START_CHIPS = 1000;
const int SMALL_BLIND = 10;
const int BIG_BLIND = 20;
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

// Player 0 = you, player 1 = computer
int chips[2];
int bet[2];     // chips put in during the current betting round
int pot;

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

void showTable(const vector<int>& board, const vector<int>& you,
               const vector<int>& cpu, bool revealCpu) {
    cout << "\n=================== TABLE ===================" << endl;
    cout << "Computer: " << chips[1] << " chips" << endl;
    showCards(revealCpu ? cpu : vector<int>{-1, -1});
    cout << "\nBoard        (pot: " << pot << ")" << endl;
    showCards(board);
    cout << "\nYou: " << chips[0] << " chips" << endl;
    showCards(you);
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
    pot += amount;
}

// If one player bet more than the other could match, give back the extra
void refundUncalled() {
    for (int p = 0; p < 2; p++) {
        int extra = bet[p] - bet[1 - p];
        if (extra > 0) {
            chips[p] += extra;
            bet[p] -= extra;
            pot -= extra;
        }
    }
}

int readInt(int lo, int hi) {
    int x;
    while (!(cin >> x) || x < lo || x > hi) {
        if (cin.eof()) exit(0);
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        cout << "Please enter a number from " << lo << " to " << hi << ": ";
    }
    return x;
}

// Rough 0-100ish rating of how good the computer's hand is
int cpuStrength(const vector<int>& hole, const vector<int>& board) {
    if (board.empty()) {
        int a = hole[0] / 4, b = hole[1] / 4;
        int hi = max(a, b), lo = min(a, b);
        int s = (hi + lo) * 3;
        if (hi == lo) s += 30;                      // pocket pair
        if (hole[0] % 4 == hole[1] % 4) s += 6;     // suited
        if (hi - lo <= 1) s += 4;                   // connected
        return s;
    }
    long long score = bestScore(combine(hole, board));
    int category = score / CATEGORY_SIZE;
    int topRank = (score / 28561) % 13;             // first tie-breaker digit
    return category * 20 + topRank;
}

// 0 = fold, 1 = check/call, 2 = raise
int cpuDecide(int toCall, bool canRaise, const vector<int>& hole,
              const vector<int>& board) {
    int s = cpuStrength(hole, board) + rand() % 21 - 10;   // some randomness
    bool preflop = board.empty();
    int raiseAt = preflop ? 60 : 45;
    int foldBelow = preflop ? 25 : 20;

    if (canRaise && s >= raiseAt) return 2;
    if (canRaise && toCall == 0 && rand() % 8 == 0) return 2;   // bluff
    if (toCall > BIG_BLIND / 2 && s < foldBelow) return 0;
    return 1;
}

// Plays one betting round. Returns the player who folded, or -1.
int bettingRound(int first, const vector<int>& board, vector<int> hands[2]) {
    int acted = 0;          // players who have acted since the last raise
    int p = first;

    while (acted < 2) {
        int other = 1 - p;
        int toCall = bet[other] - bet[p];

        // All-in players (or nothing left to do) skip their turn
        if (chips[p] == 0 || (chips[other] == 0 && toCall <= 0)) {
            acted++;
            p = other;
            continue;
        }

        // Can't raise more than the opponent is able to call
        int maxRaise = min(chips[p] - toCall, chips[other]);
        bool canRaise = maxRaise > 0;
        int callAmount = min(toCall, chips[p]);
        int action, raiseBy = 0;

        if (p == 0) {
            showTable(board, hands[0], hands[1], false);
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
            action = (choice == 3) ? 0 : choice;

            if (action == 2) {
                int minRaise = min(BIG_BLIND, maxRaise);
                cout << "Raise by how much? (" << minRaise << "-" << maxRaise << "): ";
                raiseBy = readInt(minRaise, maxRaise);
            }
        } else {
            action = cpuDecide(toCall, canRaise, hands[1], board);
            if (action == 2) {
                raiseBy = board.empty() ? BIG_BLIND * 2 : max(BIG_BLIND, pot / 2);
                if (raiseBy > maxRaise) raiseBy = maxRaise;
            }
        }

        string who = (p == 0) ? "You" : "Computer";
        if (action == 0) {
            cout << ">> " << who << " fold" << (p == 0 ? "" : "s") << "." << endl;
            return p;
        } else if (action == 1) {
            putChips(p, toCall);
            if (toCall == 0) cout << ">> " << who << (p == 0 ? " check." : " checks.") << endl;
            else cout << ">> " << who << (p == 0 ? " call " : " calls ") << callAmount << "." << endl;
            acted++;
        } else {
            putChips(p, toCall + raiseBy);
            cout << ">> " << who << (p == 0 ? " raise by " : " raises by ") << raiseBy << "." << endl;
            acted = 1;
        }
        p = other;
    }
    return -1;
}

// ------------------------------------------------------------------ game

void playHand(int dealer) {
    // Shuffle a fresh deck
    int deck[52];
    for (int i = 0; i < 52; i++) deck[i] = i;
    for (int i = 51; i > 0; i--) {
        int j = rand() % (i + 1);
        swap(deck[i], deck[j]);
    }
    int top = 0;

    vector<int> hands[2], board;
    for (int i = 0; i < 2; i++) {
        hands[0].push_back(deck[top++]);
        hands[1].push_back(deck[top++]);
    }

    pot = 0;
    bet[0] = bet[1] = 0;

    // In heads-up, the dealer posts the small blind
    int sb = dealer, bb = 1 - dealer;
    putChips(sb, SMALL_BLIND);
    putChips(bb, BIG_BLIND);
    cout << (sb == 0 ? "You post" : "Computer posts") << " the small blind (" << SMALL_BLIND << "), "
         << (bb == 0 ? "you post" : "computer posts") << " the big blind (" << BIG_BLIND << ")." << endl;

    const string STREETS[4] = {"PRE-FLOP", "FLOP", "TURN", "RIVER"};
    int folded = -1;

    for (int street = 0; street < 4 && folded == -1; street++) {
        if (street == 1) {
            for (int i = 0; i < 3; i++) board.push_back(deck[top++]);
        } else if (street > 1) {
            board.push_back(deck[top++]);
        }
        if (street > 0) bet[0] = bet[1] = 0;

        cout << "\n------------------ " << STREETS[street] << " ------------------" << endl;

        // Dealer acts first before the flop, last after it
        int first = (street == 0) ? dealer : 1 - dealer;
        folded = bettingRound(first, board, hands);
        if (folded == -1) refundUncalled();
    }

    if (folded != -1) {
        int winner = 1 - folded;
        chips[winner] += pot;
        cout << (winner == 0 ? "You win " : "Computer wins ") << pot << " chips!" << endl;
        return;
    }

    // Showdown
    cout << "\n================= SHOWDOWN =================";
    showTable(board, hands[0], hands[1], true);

    long long yourScore = bestScore(combine(hands[0], board));
    long long cpuScore = bestScore(combine(hands[1], board));
    cout << "\nYou have:      " << HAND_NAMES[yourScore / CATEGORY_SIZE] << endl;
    cout << "Computer has:  " << HAND_NAMES[cpuScore / CATEGORY_SIZE] << endl;

    if (yourScore > cpuScore) {
        chips[0] += pot;
        cout << "You win " << pot << " chips!" << endl;
    } else if (cpuScore > yourScore) {
        chips[1] += pot;
        cout << "Computer wins " << pot << " chips!" << endl;
    } else {
        chips[0] += pot / 2;
        chips[1] += pot - pot / 2;
        cout << "It's a tie! The pot is split." << endl;
    }
}

int main() {
    srand(time(0));
    chips[0] = chips[1] = START_CHIPS;

    cout << "Welcome to Texas Hold'em!" << endl;
    cout << "You and the computer each start with " << START_CHIPS << " chips." << endl;
    cout << "Blinds are " << SMALL_BLIND << "/" << BIG_BLIND << "." << endl;

    int dealer = 0;
    int handNum = 1;
    while (chips[0] > 0 && chips[1] > 0) {
        cout << "\n################ HAND " << handNum << " ################" << endl;
        playHand(dealer);
        dealer = 1 - dealer;
        handNum++;

        if (chips[0] > 0 && chips[1] > 0) {
            cout << "\nYou: " << chips[0] << " chips   Computer: " << chips[1] << " chips" << endl;
            cout << "Play another hand? (1 = yes, 0 = no): ";
            if (readInt(0, 1) == 0) break;
        }
    }

    cout << "\nFinal chips - You: " << chips[0] << "   Computer: " << chips[1] << endl;
    if (chips[1] == 0)      cout << "You took all the computer's chips. You win!" << endl;
    else if (chips[0] == 0) cout << "You're out of chips. The computer wins!" << endl;
    else                    cout << "Thanks for playing!" << endl;

    return 0;
}
