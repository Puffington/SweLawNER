
def backtrack(sentence, index, token):
    """
    Backtracks through a sentence to find the first occurrence of a token before the given index.
        sentence: iterable element that contains tags and words
        index: current position that you are in
        token: the token/tag to search for (returns after the first hit), if token:"" then get the first complete word.    
    return: (found_index, found_token) if token is found, None if not found
    """

    if index < 0 or index >= len(sentence):
        raise IndexError("Index out of range")
    
    # Backtrack from current index to beginning
    for i in range(index - 1, -1, -1):

        if token:
            if token in sentence[i][1]:
                return (i, sentence[i][0])
        else:
            if not ("o" == sentence[i][1]): #if not O then get the total word,
                if sentence[i][1][0] == "I": #if a tail of word, continue until you get complete word
                   myToken = sentence[i][1][2:len(sentence[i][1])]
                   mem,token = backtrack(sentence,i,"")

                   if(myToken in token):
                    return (mem +" "+ sentence[i][0],token)
                   else:
                    return (sentence[i][0],myToken)
                else:
                    return sentence[i]
    return ("","")



def text2int(textnum, numwords={}):
    if not numwords:
        units = [
        "noll", "ett", "två", "tre", "fyra", "fem", "sex", "sju", "åtta",
        "nio", "tio", "elva", "tolv", "tretton", "fjorton", "femton",
        "sexton", "sjutton", "arton", "nitton",]

        tens = ["", "", "tjugo", "trettio", "fyrtio", "femtio", "sextio", "sjuttio", "åttio", "nittio"]

        scales = ["hundra", "tusen", "miljon", "miljard", "biljon"]

        numwords["och"] = (1, 0)
        for idx, word in enumerate(units):    numwords[word] = (1, idx)
        for idx, word in enumerate(tens):     numwords[word] = (1, idx * 10)
        for idx, word in enumerate(scales):   numwords[word] = (10 ** (idx * 3 or 2), 0)

    current = result = 0
    for word in textnum.split():
        if word not in numwords:
            return ""
            #raise Exception("Illegal word: " + word)

        scale, increment = numwords[word]
        current = current * scale + increment
        if scale > 100:
            result += current
            current = 0

    return str(result + current)



def altSplitter(text):
    # have a list that holds two links, and if any of the links taht overlap will then link those together in one list
    # structure [ [node1,node2,node3] , [node4,node5]] if there are more 3 or more the alterntives re chained together
    #each node1 = (start,end)

    #possible issues still: the second option stops between alternatives and doesn't get all the elemet between them, evident if second alternative chains with existing one.
    sentenceHits = []
    newSentenceStorage = []
    
    for nrSent,sentence in enumerate(text):
        objPosition = []
        for nr,(word,token) in enumerate(sentence):
            if "alternative" in token:
                couldntFind = False

                
                #check prev
                #check next
                #in both cases context is ok , then do de switcharoo
                
                #back check
                backIndex,backName = backtrack(sentence,nr,"b-")
                #backIndex,backName = backtrack(sentence,nr,backToken)
                backToken = sentence[backIndex][1]
                frontIndex=0
                frontToken =""

                #check if word contains number, then make it a different type of split
                #check if other alternative numbers - if not continue as always
                res = any(char.isdigit() for char in word)
                if res:
                    tempHolder = []
                    numberMemory = nr
                    for indexNr,(wrd,tag) in enumerate(sentence[nr+1:]):
                        if "alternative" in tag:
                            found = any(char.isdigit() for char in wrd)

                            if found:
                                #found one
                                tempHolder.append((numberMemory,nr+indexNr-1))
                                numberMemory= nr+indexNr +1
                    if tempHolder:
                        #add the last section
                        tempHolder.append((numberMemory,len(sentence)-1))
                        #go to splitting section.
                        objPosition.append(tempHolder)
                        break


                #forward check
                if sentence[nr+1][1] == backToken:
                    frontToken = sentence[nr+1][1]
                    frontIndex = nr+1
                else:
                    #print(sentence)
                    for indexNr,(wrd,tag) in enumerate(sentence[nr+1:]):
                        if not tag == "o":
                            if tag[2:] in backToken or "context" in backToken:
                                #found one
                                frontToken = tag
                                frontIndex = indexNr + nr +1
                                break
                            else:
                                #couldn't find
                                couldntFind = True
                                #remove backindex
                                if nr in sentenceHits:
                                    sentenceHits.remove(nr)
                                backIndex = 0 #
                                
                        #print("tst",word,tag)

                tempNr = frontIndex
                for i in range(tempNr+1,len(sentence)-1,1):  #supposed to look for tail?
                    if frontToken[2:len(frontToken)-1] in sentence[i][1]:
                        frontIndex = i
                    else:
                        break 

                if frontIndex+1 <= len(sentence)-1:  #why this?
                    frstSplit = sentence[0:nr] + sentence[frontIndex+1:len(sentence)-1]
                else:
                    frstSplit = sentence[0:nr]
                secondSplit = sentence[0:backIndex] + sentence[nr+1:len(sentence)-1]

                #check for intersecting nodes
                thang = [backIndex,nr-1,nr+1,frontIndex]
                hit = []
                if objPosition:
                   for numero,cluster in enumerate(objPosition):
                      for location,(start,stop) in enumerate(cluster):
                         for nombrero,t in enumerate(thang):
                            if start <= t and t <= stop:
                               hit = [numero,location,nombrero]

                thang = [(backIndex,nr-1),(nr+1,frontIndex)]

                if backIndex == 0 and frontIndex == 0:  # stopper from breaking the system
                    break 

                if hit:
                    if hit[2] > 1: # the right hand object was a hit, chain it to the left 
                        objPosition[hit[0]] = [thang[0]] + objPosition[hit[0]] 
                    else: # the left hand object in thang wa a hit, chain to the right
                        objPosition[hit[0]] = objPosition[hit[0]] + [thang[1]]
                else:
                    objPosition.append(thang)

        if objPosition:
            all_combinations = [[]]
        # Iterate through each inner list in node_lists
            if len(objPosition) > 1:
                for current_list in objPosition:
                    new_combinations = []
                    for combo in all_combinations:
                        for item in current_list:
                            new_combinations.append(combo + [item])
                    all_combinations = new_combinations
            else:
                tempList = []
                for pair in objPosition[0]:
                    tempList.append([pair])
                all_combinations = tempList

            #newSentenceStorage = []
            newSentence = []
            for comb in all_combinations: #comb should hold all combinations necessary
            
                for index,pos in enumerate(objPosition):
                    if index == 0:
                        newSentence = newSentence + sentence[0:pos[0][0]] + sentence[comb[index][0]:comb[index][1]+1]
                    else:
                        pastLimit = objPosition[index-1][(len(objPosition[index-1])-1)][1]+1 #last one of the alternatives
                        newSentence = newSentence + sentence[pastLimit:pos[0][0]] + sentence[comb[index][0]:comb[index][1]+1]
                
                lastObj = objPosition[len(objPosition)-1]
                lastVal = lastObj[len(lastObj)-1][1]
                newSentence += sentence[lastVal+1:len(sentence)] # only by the end
                #add the rest of the sentence

                if not couldntFind:
                    if nrSent not in sentenceHits: #add to messages to erase
                        sentenceHits.append(nrSent)

                    newSentenceStorage.append(newSentence.copy())
                    newSentence = []

  #check if there are any more alternatives in the sentence
  #output is all sentences split.
    return newSentenceStorage,sentenceHits

testText = [ [("Barn", "B-Bearer"), ("har", "B-Modality"), ("rätt", "I-Modality"),("till", "O"),
               ("utbildning", "B-Context"), ("och", "B-Alternative"), ("grov", "B-Context"), 
               ("och", "B-Alternative"), ("hem", "B-Context"), ("förordningar", "I-Context") ,(".", "O"),
               ("hemma", "B-Jurisdiction"),("och", "B-Alternative"),("utomlands", "B-Jurisdiction")]]

testText = [[('vid', 'o'), ('tillämpning', 'b-context'), ('av', 'o'), ('bestämmelserna', 'b-context'), ('i', 'o'), ('denna', 'o'), ('balk', 'b-authority'), ('ska', 'b-modality'), ('om', 'b-condition'), ('inget', 'o'), ('annat', 'o'), ('särskilt', 'o'), ('anges', 'o'), ('en', 'o'), ('person', 'b-bearer'), ('anses', 'o'), ('vara', 'o'), ('bosatt', 'b-context'), ('i', 'o'), ('sverige', 'b-jurisdiction'), ('om', 'b-condition'), ('han', 'b-bearer'), ('eller', 'b-alternative'), ('hon', 'b-bearer'), ('har', 'o'), ('sitt', 'o'), ('egentliga', 'b-context'), ('hemvist', 'i-context'), ('här', 'o'), ('i', 'o'), ('landet', 'b-jurisdiction'), ('.', 'o')]]

testText = [[('dödar', 'b-action'), ('kvinna', 'b-bearer'), ('sitt', 'o'), ('barn', 'b-context'), ('vid', 'b-temporal'),
              ('födelsen', 'i-temporal'), ('eller', 'b-alternative'), ('eljest', 'o'), ('å', 'o'), ('tid', 'b-temporal'),
                ('då', 'o'), ('hon', 'b-bearer'), ('på', 'o'), ('grund', 'o'), ('av', 'o'), ('nedkomsten', 'b-context'),
                  ('befinner', 'o'), ('sig', 'o'), ('i', 'o'), ('upprivet', 'b-context'), ('sinnestillstånd', 'i-context'),
                    ('eller', 'b-alternative'), ('i', 'o'), ('svårt', 'b-context'), ('trångmål', 'i-context'), ('dömes', 'b-modality'),
                      ('för', 'o'), ('barnadråp', 'b-context'), ('till', 'o'), ('fängelse', 'b-context'), ('i', 'o'),
                        ('högst', 'b-temporal'), ('six', 'i-temporal'), ('år', 'i-temporal'), ('.', 'o')]]


plop = [('A', 'b-action'), ('eller', 'b-alternative'), ('X1', 'o'), ('B', 'b-action'),('X2', 'o'), ('C', 'b-temporal'),
              ('C', 'i-temporal'), ('eller', 'b-alternative'), ('X3', 'o'), ('D', 'b-temporal'), ('X4', 'o'), 
                ('eller', 'b-alternative'), ('E', 'b-temporal')]

ploppett = [('X', 'b-action'), ('eller', 'b-alternative'), ('X', 'o'), ('X', 'b-action'),('X', 'o'), ('X', 'b-temporal'),
              ('X', 'i-temporal'), ('eller', 'b-alternative'), ('X', 'o'), ('X', 'b-temporal'), ('X', 'o'), 
                ('eller', 'b-alternative'), ('X', 'b-temporal')]

fake = [('A', 'b-action'), ('eller', 'b-alternative'), ('X1', 'o'), ('B', 'b-temporal')]
blep = [('A', 'b-action'), ('X1', 'o'), ('B', 'b-temporal')]
estText = [[('A', 'b-action'), ('1.thing', 'b-alternative'), ('X1', 'o'), ('B', 'b-action'),('X2', 'o'), ('C', 'b-temporal'),
              ('C', 'i-temporal'), ('2.thang', 'b-alternative'), ('X3', 'o'), ('D', 'b-temporal'), ('X4', 'o'),
              ('3.Thung', 'b-alternative'), ('X3', 'o'), ('D', 'b-temporal'), ('X4', 'o')]]

testText = [blep,fake , plop , ploppett]

# should give
# A x2 C
# A x2 X3 D
# A x2 E
# B x2 C
# B x2 X3 D
# B x2 E


#testText = [ [("Barn", "B-Bearer"), ("har", "B-Modality"), ("rätt", "I-Modality"),(".", "O"),] ]
#testText = text     # <----- ALL TRAINING DATA
# make it all lowercase so i don't have to think bout it

temp = []
testText = [[(word.lower(), tag.lower()) for word, tag in inner_list] for inner_list in testText]

# temp = []
# short = True
# length = 15
# for i in testText:
#   if short:
#     if len(i) <= length:
#       temp.append(i)
#   else:
#     if len(i) > length:
#       temp.append(i)


print("before",testText)

Splitted,numbers = altSplitter(testText)


for i in Splitted:
    print("sentence:",i)

print("hits: ",numbers)