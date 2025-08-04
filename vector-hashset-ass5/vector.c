#include "vector.h"
#include "search.h"



void VectorNew(vector *v, int elemSize, VectorFreeFunction freeFn, int initialAllocation)
{
    v ->allocLen =4; 
    if (initialAllocation>0)
    v->allocLen=initialAllocation;
    v ->logLen=0; 

 
    v ->elemSize=elemSize; 
   
    v ->freeFn=freeFn ; 
	
    v->base= malloc( v->allocLen *v->elemSize); 
    assert(v->base!=NULL);
	
}

void VectorDispose(vector *v)
{
	assert(v != NULL);

	if(v->freeFn != NULL)
		for(int i = 0; i < v->logLen; i++)
			v->freeFn((void *)((char *) v->base+i*v->elemSize));
	
	free(v->base);
}

int VectorLength(const vector *v)
{
	assert(v != NULL);
	return v->logLen;
}

void *VectorNth(const vector *v, int position)
{
	assert (v->base!=NULL  && position >=0 && position<v->logLen); 

	void * addrs= (void *)((char*) v->base+position *v->elemSize);
	return addrs;
}

void VectorReplace(vector *v, const void *elemAddr, int position)
{   assert (v!=NULL && position >=0 && position <v->logLen);

	 void * addrs= (void*)((char*)v->base+position *v->elemSize);
	 memcpy (addrs, elemAddr, v->elemSize); 
	

}

void VectorInsert(vector *v, const void *elemAddr, int position)
{
	assert (v!=NULL && position >=0 && position<=v->logLen);
	 
	 if (v->logLen== v->allocLen){
		v->allocLen= 2*v->allocLen;
		v->base= realloc(v->base,v->allocLen*v->elemSize); 
		assert(v->base!= NULL);
	 }

	 void * nextPos= (void *) ((char *)v->base+ (position+1)*v->elemSize); 
	 memmove (nextPos, (void *)((char*)nextPos-v->elemSize), v->elemSize*(v->logLen-position)); 
	 assert(v!=NULL);
	 memcpy ((void*)((char*)nextPos-v->elemSize), elemAddr, v->elemSize);

	 v->logLen++;


}

void VectorAppend(vector *v, const void *elemAddr)
{
	VectorInsert(v, elemAddr, v->logLen);
}

void VectorDelete(vector *v, int position)
{
	 assert (v!=NULL && position >=0 && position <v->logLen); 

	  void * addrs= (char *) v->base+ position *v ->elemSize; 
	  if (v->freeFn!=NULL)
	  v->freeFn(addrs); 
     
	  if (position!=v->logLen-1)
	  memmove(addrs, (void *)((char *) addrs+v->elemSize), (v->logLen-position)*v->elemSize);

	  assert(addrs!=NULL);
	  v->logLen--; 
	
}

void VectorSort(vector *v, VectorCompareFunction compare)
{
	assert(v != NULL && compare != NULL);
	qsort(v->base, v->logLen, v->elemSize, compare);
}

void VectorMap(vector *v, VectorMapFunction mapFn, void *auxData)
{
	assert(v != NULL && mapFn != NULL);

	for(int i = 0; i < v->logLen; i++){
     void * elem = (char*) v->base+ i*v->elemSize;
		mapFn(elem, auxData);
	}
}

static const int kNotFound = -1;
int VectorSearch(const vector *v, const void *key, VectorCompareFunction searchFn, int startIndex, bool isSorted)
{
	assert(v != NULL && key !=NULL && searchFn!=NULL && startIndex >=0 && startIndex <=v->logLen);

	
	size_t elnum = v->logLen -startIndex; 
	void* startAddrs= (char *) v->base+startIndex*v->elemSize; 

   
	void* element;
	if(!isSorted)
	element = lfind(key, startAddrs, &elnum, v->elemSize, searchFn);
	else
	element= bsearch(key, startAddrs, elnum, v->elemSize, searchFn);
	
	if(element != NULL){
		int num = ((char *)element -(char *) v->base)/ v->elemSize; 
		return num ;
	}

	
	return kNotFound;
}