#!/usr/bin/env python

import random # for seed, random
import sys    # for stdout



################################### TEST PART ##################################
################################################################################

def test(score, plusScores, minusScores, srAligned1, srAligned2):
    print("\n>>>>>>START TEST<<<<<<")

    if testsrs(score, plusScores, minusScores, srAligned1, srAligned2):
        sys.stdout.write(">>>>>>>Test SUCCESS:")
        sys.stdout.write("\n\t\t" + "Score: "+str(score))
        sys.stdout.write("\n\t\t+ " + plusScores)
        sys.stdout.write("\n\t\t  " + srAligned1)
        sys.stdout.write("\n\t\t  " + srAligned2)
        sys.stdout.write("\n\t\t- " + minusScores)
        sys.stdout.write("\n\n")
    else:
        sys.stdout.write("\t>>>>!!!Test FAILED\n\n")


# converts character score to int
def testScoreToInt(score):
    if score == ' ':
        return 0
    return int(score)


# computes sum of scores
def testSumScore(scores):
    result = 0
    for ch in scores:
        result += testScoreToInt(ch)
    return result


# test each characters and scores
def testValidateEach(ch1, ch2, plusScore, minusScore):
    if ch1 == ' ' or ch2 == ' ':
        return plusScore == 0 and minusScore == 2
    if ch1 == ch2:
        return plusScore == 1 and minusScore == 0
    return plusScore == 0 and minusScore == 1


# test and validates srs
def testsrs(score, plusScores, minusScores, srAligned1, srAligned2):
    if len(plusScores) != len(minusScores) or len(minusScores) != len(srAligned1) or len(srAligned1) != len(
            srAligned2):
        sys.stdout.write("d mismatch! \n")
        return False

    if len(plusScores) == 0:
        sys.stdout.write("d is Zero! \n")
        return False

    if testSumScore(plusScores) - testSumScore(minusScores) != score:
        sys.stdout.write("Score mismatch to score strings! TEST FAILED!\n")
        return False
    for i in range(len(plusScores)):
        if not testValidateEach(srAligned1[i], srAligned2[i], testScoreToInt(plusScores[i]),
                                testScoreToInt(minusScores[i])):
            sys.stdout.write("Invalid scores for position " + str(i) + ":\n")
            sys.stdout.write("\t char1: " + srAligned1[i] + " char2: " +
                             srAligned2[i] + " +" + str(testScoreToInt(plusScores[i])) + " -" +
                             str(testScoreToInt(minusScores[i])) + "\n")
            return False

    return True

######################## END OF TEST PART ######################################
################################################################################

def helper1(sr1, sr2,ol):

        if (sr1,sr2) in ol:
            return ol[sr1,sr2]
	if len(sr1) == 0:
            ol[sr1,sr2]=len(sr2) * -2, len(sr2)*" ",len(sr2)*"2", len(sr2) * " ", sr2
            return len(sr2) * -2, len(sr2)*" ",len(sr2)*"2", len(sr2) * " ", sr2
        ############################
	if len(sr2) == 0:
           
            ol[sr1,sr2]= len(sr1)* -2,len(sr1)*" ", len(sr1)*"2", sr1, len(sr1)*" "
            return len(sr1)* -2,len(sr1)*" ", len(sr1)*"2", sr1, len(sr1)*" "
    ###################################
        bw = helper1(sr1[1:], sr2[1:],ol)
        if sr1[0] == sr2[0]: 
            ol[sr1,sr2]=bw[0]+1,"1"+bw[1]," "+bw[2], sr1[0]+bw[3],sr2[0]+bw[4]
            return bw[0]+1,"1"+bw[1]," "+bw[2], sr1[0]+bw[3],sr2[0]+bw[4]
        ###################################    
        t = bw[0] - 1," "+ bw[1],"1"+bw[2],sr1[0]+bw[3],sr2[0]+bw[4]
        bwout = helper1(sr1,sr2[1:],ol)
        bwout = bwout[0]-2," "+bwout[1],"2"+bwout[2]," "+bwout[3], sr2[0]+bwout[4]
	if bwout[0] > t[0]:
            t=bwout
         ###################################   
        bwout = helper1(sr1[1:], sr2, ol)
        bwout = bwout[0]-2," "+bwout[1],"2"+bwout[2], sr1[0]+bwout[3], " "+bwout[4]
        if bwout[0] > t[0]:
            t = bwout
#########final res
        ol[sr1,sr2]=t
        return t


###########
############
#######33
def forrand(el1, el2):
	assert el1 > 0, \
	       "Minimum d passed to forrand" \
	       "must be a positive number" 
	assert el2 >= el1, \
	       "Maximum d passed to forrand must be at " \
	       "as large as the specified minimum d"
	sr = ""
	d = random.choice(xrange(el1, el2 + 1))
	b = ['A', 'T', 'G', 'C']
	for i in xrange(0, d):
		sr += random.choice(b)
	return sr


##########for printing res
def printr(align, out = sys.stdout):
    
    out.write("Optimal r score is " + str(align[0]) + "\n")
    
# Unit test main in place to do little more than
# exercise the above algorithm.  As written, it
# generates two fairly short DNA srs and
# determines the optimal r score.
#
# As you change the implementation of helper1
# to use memoization, you should change the 8s to 40s and
# the 10s to 60s and still see everything execute very
# quickly.
 
 ####### main part
def main():
	while (True):
		sys.stdout.write("Generate random DNA srs? ")
		fres = sys.stdin.readline()
		if fres == "no\n": break
		sr1 = forrand(200, 250)
		sr2 = forrand(200, 250)
                #sr1="TGTCGAGAATATCTTTCCTGTGGCTCAGACGCAGCGGTCCCCGTAGTCAA"
                #sr2="AGCCGGGGTAATGCGCACGGGAGCCTGCATTTACAATAGCCAGGTGCCCATTTTCAAC"
		sys.stdout.write("Aligning these two srs: " + sr1 + "\n")
		sys.stdout.write("                            " + sr2 + "\n")
                ol ={}
		r = helper1(sr1, sr2, ol)
                ol[sr1,sr2]=r
		printr(r)
		test(r[0], r[1], r[2], r[3], r[4])
	
if __name__ == "__main__":
  main()