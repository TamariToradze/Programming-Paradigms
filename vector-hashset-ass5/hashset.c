#include "hashset.h"
#include <assert.h>
#include <stdlib.h>
#include <string.h>

void HashSetNew(hashset *h, int elemSize, int numBuckets,
		HashSetHashFunction hashfn, HashSetCompareFunction comparefn, HashSetFreeFunction freefn)
{
	assert(elemSize > 0&& numBuckets>0 && hashfn !=NULL && comparefn!=NULL) ;
	
   h ->elemSize= elemSize; 
   h->numBuckets= numBuckets; 
   h ->logLen=0; 
   h ->hashfn= hashfn; 
   h->comparefn=comparefn; 
   h->freefn= freefn; 
	

	h->base = malloc(numBuckets * sizeof(vector));
	
	assert(h->base != NULL);
	
	for(int i = 0; i < numBuckets; i++){
		vector * addr= (vector *)h->base + i; 
				VectorNew(addr, elemSize, freefn, 0);
	}
}

void HashSetDispose(hashset *h)
{     assert (h!=NULL);
 if (h->freefn!=NULL){ 
	  for ( int i =0; i<h->numBuckets; i++){
		vector * addr=(vector *)h ->base+i;
		VectorDispose(addr); 
	  }
	  free(h ->base);
 }
}

int HashSetCount(const hashset *h)
{
	assert(h != NULL);

	return h->logLen;
}

void HashSetMap(hashset *h, HashSetMapFunction mapfn, void *auxData)
{
  assert (h!=NULL && mapfn!=NULL); 

  for( int i =0; i <h->numBuckets; i++){
	vector * addr=(vector *) ((char *) h ->base +i*sizeof(vector)); 
	 VectorMap(addr, mapfn, auxData);
  }

}

void HashSetEnter(hashset *h, const void *elemAddr)
{
	 assert(h!=NULL && elemAddr !=NULL);
	  int index=h->hashfn(elemAddr , h->numBuckets); 
	
	
	  vector * myVec= (vector *) ((char *)h->base+index*sizeof(vector)); 

	int ind= VectorSearch(myVec, elemAddr, h->comparefn, 0, false); 
	if (ind ==-1){
	VectorAppend(myVec, elemAddr); 
	h->logLen++;
	}
    
	if (ind!=-1)
	{
		VectorReplace(myVec, elemAddr, ind);
		
	}

}

void *HashSetLookup(const hashset *h, const void *elemAddr)
{
	 assert ( h!=NULL && elemAddr!=NULL);

	 int index= h -> hashfn(elemAddr, h->numBuckets); 
	
	  vector * myVec= (vector *) ((char *)h->base+index*sizeof(vector)); 

    int   elmindex= VectorSearch (myVec, elemAddr, h->comparefn, 0, false); 
	if (elmindex==-1)
	return NULL; 
   
   return VectorNth(myVec, elmindex) ; 

}