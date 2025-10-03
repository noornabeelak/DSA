def sec_largest(arr):
    sec_lar=-1
    lar=-1

    for i in range(len(arr)):
        if arr[i] > lar:
            lar=arr[i]
    for i in range(len(arr)):
        if arr[i]>sec_lar and arr[i]!=lar:
            sec_lar=arr[i]
    return sec_lar

if __name__=="__main__":
    arr=[1,2,25,3,4,5,28,29,99]
    print(sec_largest(arr))
    
        
