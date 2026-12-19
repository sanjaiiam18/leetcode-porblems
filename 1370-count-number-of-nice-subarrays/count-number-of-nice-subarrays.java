class Solution {
    public int numberOfSubarrays(int[] nums, int k) {
      return atmost(nums,k)-atmost(nums,k-1);
        
    }
    public int atmost(int[] nums,int k){
          int left=0;
        int count=0;
        int ans=0;
        for(int i=0;i<nums.length;i++){
            if(nums[i]%2!=0){
                count++;
            }
            while(count>k){
                if(nums[left]%2!=0){
                    count--;
                }
  left++;
            }
            ans+=i-left+1;
        }
return ans;
    }
}