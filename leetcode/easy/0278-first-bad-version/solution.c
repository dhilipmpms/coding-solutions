    {
        int mid = l +(r-l) / 2;
        if (isBadVersion(mid))
        {
            // firstBadVersion = mid;
            r = mid-1;
        }
        else
        {   
            l = mid+1;
        }
    }
    return l;
    
}
    while (l<=r)
