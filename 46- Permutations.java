class Solution {
     List<List<Integer>> lli =new ArrayList<>();
    public List<List<Integer>> permute(int[] nums) {
        permutate(new ArrayList<>(),nums);
        return lli;
    }
    private void permutate(List<Integer> tempList,int[] nums)
    {
        if(tempList.size()==nums.length)
        {
            lli.add(new ArrayList<>(tempList));
            return;
        }
        for(int i=0;i<nums.length;i++)
        {
            if(tempList.contains(nums[i]))
                continue;
            tempList.add(nums[i]);
            permutate(tempList,nums);
            tempList.remove(tempList.size()-1);
        }
    }
}
