class Solution {
    public:
        int convertArray(vector<int>& nums) {
            int answer = 1000001;
            for (int direction = 0; direction < 2; direction++) {
                vector<int> dp(1001);
                for (int i = 0; i < nums.size(); i++) {
                    int x = nums[direction == 0 ? i : nums.size() - 1 - i];
                    int best = 1000001;
                    for (int y = 0; y <= 1000; y++) {
                        best = min(best, dp[y]);
                        dp[y] = best + abs(x - y);
                    }
                }
                answer = min(answer, *min_element(dp.begin(), dp.end()));
            }
            return answer;
        }
};
