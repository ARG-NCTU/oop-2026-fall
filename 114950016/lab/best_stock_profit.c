/* LeetCode 121: maintain the minimum price seen before today's sale. */
int maxProfit(int* prices, int pricesSize) {
    if (pricesSize < 2) return 0;
    int lowest = prices[0];
    int best = 0;
    for (int day = 1; day < pricesSize; ++day) {
        int gain = prices[day] - lowest;
        if (gain > best) best = gain;
        if (prices[day] < lowest) lowest = prices[day];
    }
    return best;
}
