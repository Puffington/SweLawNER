#from networkx import is_empty
#import spacy
#from spacy.lang.sv import Swedish
#import spacy_wrap
#import os

from pyswip import Prolog
import clingo

#answers = clyngor.solve(files=["world_knowledge.lp"])

#from transformers import AutoTokenizer, AutoModel, pipeline
#from spacy_transformers import TransformersLanguage, TransformersTokenizer

#import spacy_transformers


text = "En försäkrad som är gravid har rätt till graviditetspenning"

## pre processing text ------------
# Add other components as needed
#pre_nlp = spacy.blank("sv")
#swedish_nlp = spacy.load('sv_core_news_lg')
#lemmatizer = swedish_nlp.get_pipe("lemmatizer")



# model_path = 'KB/bert-base-swedish-cased'
# tokenizer = AutoTokenizer.from_pretrained(model_path, use_fast = False )
#ner_model = 'KB/bert-base-swedish-cased-ner'

print("------------------  reading   --------------")
#nlp = pipeline('ner', model='KB/bert-base-swedish-cased-ner', tokenizer='KB/bert-base-swedish-cased-ner')
#doc = nlp(text)

print("pipeline components")

#for ent in doc:
#    print(ent)
print("done")
# Print the tokens

#print([token.text for token in doc])
#print(doc.ents)
#print(nlp.pipe_names)

# Create Prolog instance
prolog = Prolog()

# Consult the Prolog file
prolog.consult("prolog_code.pl")
#prolog.consult('D:\\desktop\\MASTERS\\prototype\\knowledge_base.pl')
#prolog.assertz("parent(bob,emma)")

#prologSetup.testingu()


# 

print("LOGIC ------------ CODING ---------------")
# Prolog STUFF ----------------------
#print(list(prolog.query("palindrome([1,2,_,1])")))
#print(prolog.query("parent(X,Y)"))
#print(repr(list(prolog.query("parent(A,_B)"))))

#true  x=x
# (X = 1, X \= 1).

# make all contraints and rules true, so that they can easily be prrogrammed into prolog.

#should there be type of rules? like ifrule
prolog.assertz("rules(bob)")
prolog.assertz("rules(ann)")
prolog.assertz("variables(cindy)")
prolog.assertz("variables(sid)")

prolog.assertz(" law(X,Y) :- variables(X),rules(Y)")

#prolog.query("add_rule(,)")
#prolog.assertz("restriction([Age #< 21, Age #> 18])") 
#prolog.query("add_rule('AGE' #< 55)")


# restrictions find the possible 


# test 1: ge voting - overlap
# tet 2: if adult not aallowed in kindergarten
# test 3:  


# the customer may not enter the store after 11 AM
# Bob cannot enter coop after 11 am



#assumption NER is done for now

# find weaknesses - the reasons why it doesn't work.
# chatgpt - read this text, give the the rules from it.



# make one conflict, make one not conflict (from legal database)
# draw a system model- what is input what is process output -!

# !!!!! warning - conflict rule 17:33 and rule 12:44 !!!!!!!
#you can vote after 18 of age, you cannot vote before 21 of age

# testExample = [
#     ("You", "B-<Bearer>"),
#     ("can", "B-<Permission>"),
#     ("vote", "B-<hasAction>"),
#     ("after", "B-<TemporalInterval>"),
#     ("18", "I-<TemporalInterval>"),
#     ("of", "O"),
#     ("age", "B-<DependentVariable>"),
#     (",", "O")
#   ]

testExample  = [
  [
    ("You", "B-<Bearer>"),
    ("can", "B-<Permission>"),
    ("vote", "B-<hasAction>"),
    ("after", "B-<TemporalInterval>"),
    ("18", "I-<TemporalInterval>"),
    ("of", "O"),
    ("age", "B-<DependentVariable>"),
    (",", "O")
  ],
  [
    ("you", "B-<Bearer>"),
    ("cannot", "B-<Prohibition>"),
    ("vote", "B-<hasAction>"),
    ("before", "B-<TemporalInterval>"),
    ("24", "I-<TemporalInterval>"),
    ("of", "O"),
    ("age", "B-<DependentVariable>"),
    (".", "O")
  ]
]

testExample = [
    [("en", "O"), ("arbetare", "B-Bearer"), ("får", "B-Modality"), ("inte", "I-Modality"),
      ("lämna", "B-Action"), ("Arbetsplatsen", "B-Context"), ("före", "B-Temporal"), ("15:00", "B-Temporal"), (".", "O")],

[("en", "B-Bearer"), ("arbetare", "B-Bearer"), ("får", "B-Modality"), ("lämna", "B-Action"),
  ("Arbetsplatsen", "B-Context"), ("före", "B-Temporal"), ("15:00", "B-Temporal"), (".", "O")],

[("en", "B-Bearer"), ("arbetare", "B-Bearer"), ("får", "B-Modality"), ("lämna", "B-Action"),
  ("Arbetsplatsen", "B-Context"), ("före", "B-Temporal"), ("15:00", "B-Temporal"), (".", "O")]
]


# make loop that goes through the text and builds a sentence for the whole thing
# check for permission state first
# make can and cannot vote a few things
# bearer might alsso need to be included as a type of ID



#before after between
tempDictionary = {"before":"#<","after":"#>"}
ruleBuild = ""
depmem = ""
DependentVar = ""
createdText = ""
tempVal = "X"

rulesets = []

#make a loop before that checks each rule

for nr in range(len(testExample)):
    jumbleOfWords = testExample[nr]

    #if no tempval was found make note and use the last tempval
    for word,label in jumbleOfWords:
        if("TemporalInterval" in label):
            if word.isnumeric() :
                ruleBuild += " " + word
            elif word.lower() in tempDictionary.keys() :
                if not ruleBuild:
                    ruleBuild += tempVal
                ruleBuild += " " + tempDictionary[word]
            else:
                print("found unknown word --- error --- ")
            #check first for a bearer???
        elif("Bearer" in label):
            print("var.")
            #check first for a bearer???
        elif("Dependent" in label):
            DependentVar = word.capitalize()

    if not DependentVar:
        DependentVar  = depmem
        
    depmem = DependentVar
    ruleBuild = ruleBuild.replace(tempVal,DependentVar)
    rulesets.append([DependentVar , ruleBuild])
    DependentVar = ""
    ruleBuild = ""
    print("rl.")


#if no dependentvar, make the one last time (should probably make this a class thing, maybe later)
#restrText = "restrictions("+DependentVar +",["+ ruleBuild +"])"
#print(restrText)

#go through each word and make them all fit
listOfUsedWords = []
currentword=""
restriction = ""
listOfRestrictions = []
for word,rules in rulesets:
    if not word in listOfUsedWords:
        currentword = word

        for word,rules in rulesets:
            if word == currentword:
               if restriction:
                   restriction +=","
               restriction += " "+ rules
        listOfRestrictions.append("restrictions( "+ word +" ,[" + restriction +"])")
        listOfUsedWords.append(word)

print("words in the list",listOfUsedWords)

#"restrictions(Age,[Age #> 18, Age #< 21])"
#prolog.assertz("restrictions(Age,[Age #> 18, Age #< 21])")
#prolog.assertz("restrictions(Age,[18 #< Age, Age #< 24, Age #< 21])")

for rule in listOfRestrictions:
    prolog.assertz(rule)
# parent(child,adult)

#texty = "restrictions(X)"
#texty = "check_voting_conflict(Age)"

texty = "clause(fruit(tomato),Body)"

texty = "check_overlap(Age)"
texty = "check_voting_conflict(Age)"


ans = list(prolog.query(texty))
AnsAmount = len(ans)

print("answers:" , AnsAmount)
if AnsAmount == 0:
    print('false')
elif AnsAmount == 1:
    if ans == [{}]:
        print("true")
    else:
        print(ans)
elif AnsAmount > 1:
    for res in range(AnsAmount):
        print(ans[res])

#ID, Logic, Target, Reward
#for res in prolog.query("parent(bob,_A)"):
#print(res)

#experimentation -----------------------



program = """ 
missed(alice).

penalised(P) :- missed(P).
report_submitted(P) :- missed(P).
excused(P) :- report_submitted(P).

contradicts(P) :- penalised(P), excused(P).

% :- not contradicts(P).
"""


temp = """
state(alice, penalised).
state(alice, excused).

state(bob, penalised).
state(carol, excused).

contradiction(P) :- state(P, penalised), state(P, excused).

:- contradiction(P).
"""


#:- abc(P)  - illegal if statement is true  ()
control = clingo.Control()

control.add("base", [], program)
control.ground([("base", [])])

with control.solve(yield_ = True) as handle:
    for model in handle:
        atoms = model.symbols(shown=True)  # All shown atoms
        for atom in atoms:
            print("Found:", atom)




#answers = clingo.solve(files=["basicPhrases.lp"])
#print(answers)


# % Base facts 
# missed(meeting, alice). 

#     % Rule 1: If a person misses a meeting, they must be penalised
#     penalised(P) :- missed(meeting, P).

#     % Rule 2: If a person misses a meeting, they must submit a report
#     submitted_report(P) :- missed(meeting, P).

#     % Rule 3: If a person submits a report, they are excused from penalties
#     :- submitted_report(P), penalised(P).
# "

#have more descriptive output - ID? rules 