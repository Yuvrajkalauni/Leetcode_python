class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        
        first_str = strs[0]    #Take first string 
        
        for i in range(len(first_str)):  
            char = first_str[i]
            
            for s in strs[1:]:     # Loop for checking 1st character with all other string 
                if i == len(s) or s[i] != char:   # if miss match character is found it return match chracter 
                    return first_str[:i]  # sliceing technique to return match character
                    
        return first_str
            

        