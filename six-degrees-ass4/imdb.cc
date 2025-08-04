using namespace std;
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
#include <stdlib.h>
#include <string.h>
#include "imdb.h"

const char *const imdb::kActorFileName = "actordata";
const char *const imdb::kMovieFileName = "moviedata";

struct elm
{  const void * name; 
   const void *file;
};

imdb::imdb(const string& directory)
{
  const string actorFileName = directory + "/" + kActorFileName;
  const string movieFileName = directory + "/" + kMovieFileName;
  
  actorFile = acquireFileMap(actorFileName, actorInfo);
  movieFile = acquireFileMap(movieFileName, movieInfo);
}

bool imdb::good() const
{
  return !( (actorInfo.fd == -1) || 
	    (movieInfo.fd == -1) ); 
}

// compare two name
int  actCompare(const void * a, const void * b)
{    int offset= *(int *)b;

	elm * data = (elm*)a;

	char* actorName = (char *)((char *)data->file + offset);

	return strcmp((char *)data->name , actorName);
	
}
// add \0 
int check (int & nameLength ){
	if (nameLength%2==0)
	nameLength = nameLength+2; 
else nameLength ++;
return nameLength ; 
}

//add movie in the vector
void addMovie(vector<film>& films,char * moviePos, int year){
	film movie; 
	 movie.title= moviePos;
	 movie.year= 1900+year; 
	 films.push_back (movie);
}

//find first movie of the actor
int * findFirst(int length , short * movieNum ){
	int * first;
	if (length %4==0)
first = (int*)(movieNum+1); 
else
 first = (int *)((char *) movieNum +sizeof(short)+2);

return first; 
}


// you should be implementing these two methods right here... 
bool imdb::getCredits(const string& player, vector<film>& films) const 
{	 
    	
	elm data;
	data.name = player.c_str();
	data.file = actorFile;

	int actorNum= *(int *)actorFile;

	int * offset = (int *)bsearch(&data, (char *)actorFile + sizeof(int), actorNum ,sizeof(int), actCompare);

	if(offset == NULL)
		return false;


	char* actorPosition= (char*) actorFile+ *offset;
	int nameLength = strlen(actorPosition);
   int length =	check (nameLength);
	short * movieNum = (short *)(actorPosition +length); 
int  movieNumber= *movieNum;


length = length +sizeof(short); 

int * first =findFirst(length, movieNum);


for (int i =0; i<movieNumber; i++){
	char * moviePos= (char *) movieFile+ *(first+i);
	 int  year = * (char *) ( moviePos +strlen (moviePos)+1); 
	addMovie(films, moviePos, year); 
}
	return true;
}

//comapres 
int movieCompare(const void * a, const void * b)
{   int offset = *(int *)b;
	elm *dataOfMovie = (elm *)a;


	char * name= (char *)((char *)dataOfMovie->file + offset);
	int year = *(char *)(name+ strlen(name) + 1);

	film spfilm;
	spfilm.year = 1900+year;
	spfilm.title = name;

    film structMovie = *(film *)dataOfMovie->name;
	if(structMovie  == spfilm)
		return 0;
     if(structMovie < spfilm)
		return -1;

	return 1;
}

int checkTitle(int & titleLength){
	if ((titleLength +1)%2==1)
	return titleLength+2;
return titleLength+3;
}


int * findFirstActor (int length , short * numOfPlayers ){
	int *first;
	if(length % 4 == 0)
	 first=	 (int *)(numOfPlayers + 1);
	else
		first= (int *)((char *)numOfPlayers + sizeof(short) + 2);
	return first;
}

bool imdb::getCast(const film& movie, vector<string>& players) const
{
    elm movieStruct;
	movieStruct.name= &movie;
	movieStruct.file = movieFile;

	int movieNum = *(int *)movieFile;

	int *offset= (int *)bsearch(&movieStruct, (char *)movieFile + sizeof(int), movieNum,sizeof(int), movieCompare);
	 
	     int numOfBytes=  *offset;
	if(offset== NULL)
		return false;


	char * moviePosition = (char *)movieFile + numOfBytes;
	  int titleLength = strlen(moviePosition);
      int length = checkTitle (titleLength);
	  short * numOfPlayers = (short *)(moviePosition + length);
	
	length = length +sizeof(short);
    

	int *first= findFirstActor (length , numOfPlayers);
	
    int membersNum = *numOfPlayers;

	for(int i = 0; i < membersNum; i++)
	{
		int cur= *(first + i); 
		char * player = (char *)actorFile + cur;
		players.push_back(player);
	}

	return true;
}

imdb::~imdb()
{
  releaseFileMap(actorInfo);
  releaseFileMap(movieInfo);
}

// ignore everything below... it's all UNIXy stuff in place to make a file look like
// an array of bytes in RAM.. 
const void *imdb::acquireFileMap(const string& fileName, struct fileInfo& info)
{
  struct stat stats;
  stat(fileName.c_str(), &stats);
  info.fileSize = stats.st_size;
  info.fd = open(fileName.c_str(), O_RDONLY);
  return info.fileMap = mmap(0, info.fileSize, PROT_READ, MAP_SHARED, info.fd, 0);
}

void imdb::releaseFileMap(struct fileInfo& info)
{
  if (info.fileMap != NULL) munmap((char *) info.fileMap, info.fileSize);
  if (info.fd != -1) close(info.fd);
}