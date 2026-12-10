class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        Map<Integer,Integer> h=new HashMap<>();
        int i=0;
        for(int n:nums)
            h.put(n,i++);
        for(int[] n:operations)
        {
            nums[h.get(n[0])]=n[1];
            h.put(n[1],h.get(n[0]));
        }
        return nums;
    }
}
