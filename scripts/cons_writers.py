"""Who wrote each passage. Every verse of the book belongs to exactly one entry (the build stops if one is missed or counted twice).

w(first, last, who, kind, note, verses, by=None, src=None, sure=None)
  who   the person whose words the passage gives, by the name on the Individuals list
  kind  own: the writer tells his own account or speaks for himself; retell: a later narrator retells older records;
        quoted: a letter, record, or speech set down in its author's own words
  by    for quoted passages, the writer who put it in the record
  src   the older record behind a retold passage
  sure  None when the text settles it, 'inferred' when it takes a step of reasoning
A speech gets its own entry only where the text says how its words came to be written down.
"""
import re

W = []
N, J, M, MO, AL = 'Nephi', 'Jacob', 'Mormon', 'Moroni (son of Mormon)', 'Alma the Younger'


def w(a, b, who, kind, note, v, by=None, src=None, sure=None):
    W.append(dict(a=a, b=b, who=[who], kind=kind, note=note, v=v.split('; '), by=by, src=src, sure=sure))


# ---- 1 Nephi ----
w('1 NEPHI 1:1', '1 NEPHI 9:6', N, 'own', "Nephi names himself in the first verse and says he makes the record with his own hand. These chapters tell Nephi's story and also shorten the record of his father, Lehi. Nephi says he will finish with Lehi's record and then turn to his own life. That turn seems to come at 1 Nephi 10:1, though Nephi never says exactly where Lehi's record stops.", '1 NEPHI 1:1; 1 NEPHI 1:3; 1 NEPHI 1:17; 1 NEPHI 10:1', src='The record of Lehi, in part')
w('1 NEPHI 10:1', '1 NEPHI 19:24', N, 'own', "Nephi announces an account of his own “reign and ministry” and stays in the first person throughout, from his vision of the tree to the voyage across the sea.", '1 NEPHI 10:1; 1 NEPHI 14:28; 1 NEPHI 19:3')
w('1 NEPHI 20:1', '1 NEPHI 21:26', 'Isaiah', 'quoted', "Nephi reads these two chapters to his brothers from the plates of brass and copies them into his own record. The introduction comes just before, in 1 Nephi 19:23-24, and Nephi picks up his account again at 1 Nephi 22:1.", '1 NEPHI 19:23; 1 NEPHI 19:24; 1 NEPHI 22:1', by=N)
w('1 NEPHI 22:1', '1 NEPHI 22:31', N, 'own', "Nephi explains the Isaiah chapters to his brothers and closes the book in his own name.", '1 NEPHI 22:1; 1 NEPHI 22:29')
# ---- 2 Nephi ----
w('2 NEPHI 1:1', '2 NEPHI 5:34', N, 'own', "Nephi is the writer, even where the “I” belongs to Lehi. Lehi's last words to his family fill most of chapters 1 through 4, and Nephi reports them as speech: “said he” in 2 Nephi 1:4 and 1:5 is Nephi's voice. Nephi's own story picks up again at 2 Nephi 4:13.", '2 NEPHI 1:1; 2 NEPHI 1:4; 2 NEPHI 1:5; 2 NEPHI 1:6; 2 NEPHI 4:14; 2 NEPHI 4:15; 2 NEPHI 5:31')
w('2 NEPHI 6:1', '2 NEPHI 6:18', J, 'quoted', "Jacob gives this sermon, and Nephi has it written into the record. Verse 1 is a title in someone else's voice, and Jacob begins speaking as “I, Jacob” in verse 2. Jacob starts reading Isaiah in verse 6.", '2 NEPHI 6:1; 2 NEPHI 6:2; 2 NEPHI 11:1', by=N)
w('2 NEPHI 7:1', '2 NEPHI 8:25', 'Isaiah', 'quoted', "Jacob reads these chapters aloud in the middle of his sermon. Jacob names Isaiah as the source before the reading and says “I have read these things” right after it.", '2 NEPHI 6:4; 2 NEPHI 6:5; 2 NEPHI 9:1', by=N)
w('2 NEPHI 9:1', '2 NEPHI 10:25', J, 'quoted', "Jacob returns to his own words after the reading from Isaiah. The sermon takes two days, with a break at the end of chapter 9. Nephi then says that Jacob taught much more, and that only these things were written.", '2 NEPHI 9:1; 2 NEPHI 9:54; 2 NEPHI 10:1; 2 NEPHI 11:1', by=N)
w('2 NEPHI 11:1', '2 NEPHI 11:8', N, 'own', "Nephi steps back in to explain why the record includes Jacob's words and why more of Isaiah comes next.", '2 NEPHI 11:1; 2 NEPHI 11:2; 2 NEPHI 11:8')
w('2 NEPHI 12:1', '2 NEPHI 24:32', 'Isaiah', 'quoted', "Nephi copies thirteen chapters of Isaiah without a break. Nephi introduces them in 2 Nephi 11:8 and starts explaining them in 2 Nephi 25:1.", '2 NEPHI 11:8; 2 NEPHI 12:1; 2 NEPHI 25:1', by=N)
w('2 NEPHI 25:1', '2 NEPHI 33:15', N, 'own', "Nephi explains Isaiah, gives his own prophecy, and says goodbye. Nephi also works Isaiah's words into his own without saying so. For example, 2 Nephi 30:11-15 repeats 2 Nephi 21:5-9 almost word for word. This entry counts those verses as Nephi's, since Nephi does not set them apart.", '2 NEPHI 25:1; 2 NEPHI 25:7; 2 NEPHI 30:11; 2 NEPHI 21:5; 2 NEPHI 33:3')
# ---- Jacob to Omni ----
w('JACOB 1:1', 'JACOB 5:1', J, 'own', "Jacob takes over the small plates when Nephi tells him to. The sermon in chapters 2 and 3 opens with a title that calls Jacob by name, but Jacob is still the writer: Jacob 1:17 says these are the words he taught in the temple.", 'JACOB 1:1; JACOB 1:2; JACOB 1:17; JACOB 2:1; JACOB 4:1')
w('JACOB 5:2', 'JACOB 5:77', 'Zenos', 'quoted', "Jacob copies the whole allegory of the olive tree from the prophet Zenos. Jacob asks whether his people remember reading it, which means they already had it in writing.", 'JACOB 5:1; JACOB 5:2; JACOB 6:1', by=J)
w('JACOB 6:1', 'JACOB 7:27', J, 'own', "Jacob explains the allegory, tells of his debate with Sherem, and ends his writing by handing the plates to his son Enos.", 'JACOB 6:1; JACOB 7:26; JACOB 7:27')
w('ENOS 1:1', 'ENOS 1:27', 'Enos', 'own', "Enos names himself in the first verse and writes the whole book.", 'ENOS 1:1; ENOS 1:23')
w('JAROM 1:1', 'JAROM 1:15', 'Jarom', 'own', "Jarom writes “a few words” because his father, Enos, told him to, and passes the plates to his son Omni.", 'JAROM 1:1; JAROM 1:14; JAROM 1:15')
w('OMNI 1:1', 'OMNI 1:3', 'Omni', 'own', "The book of Omni has five writers. Omni, the first of them, writes only three verses.", 'OMNI 1:1; OMNI 1:3')
w('OMNI 1:4', 'OMNI 1:8', 'Amaron', 'own', "Amaron writes in “the book of my father,” which explains why the book keeps Omni's name.", 'OMNI 1:4; OMNI 1:8')
w('OMNI 1:9', 'OMNI 1:9', 'Chemish', 'own', "Chemish writes a single verse. In it, Chemish says that he saw his brother, Amaron, write the last entry by hand.", 'OMNI 1:9')
w('OMNI 1:10', 'OMNI 1:11', 'Abinadom', 'own', "Abinadom writes two verses about war and says he knows of no new revelation.", 'OMNI 1:10; OMNI 1:11')
w('OMNI 1:12', 'OMNI 1:30', 'Amaleki', 'own', "Amaleki writes more than the four before him combined. Amaleki fills the last of the small plates and gives them to King Benjamin.", 'OMNI 1:12; OMNI 1:23; OMNI 1:25; OMNI 1:30')
w('WORDS OF MORMON 1:1', 'WORDS OF MORMON 1:18', M, 'own', "Mormon writes this book hundreds of years after Amaleki to explain why the small plates are part of his record. In verse 12 Mormon moves from explaining to telling history, which leads into the book of Mosiah.", 'WORDS OF MORMON 1:1; WORDS OF MORMON 1:3; WORDS OF MORMON 1:9; WORDS OF MORMON 1:12')
# ---- Mosiah ----
PN = 'The plates of Nephi'
w('MOSIAH 1:1', 'MOSIAH 2:8', M, 'retell', "Mormon does not name himself in Mosiah. Words of Mormon gives the answer just before: Mormon says the rest of his record comes from the plates of Nephi and picks up with King Benjamin.", 'WORDS OF MORMON 1:5; WORDS OF MORMON 1:9; WORDS OF MORMON 1:12; MOSIAH 1:1', src=PN)
w('MOSIAH 2:9', 'MOSIAH 3:27', 'Benjamin', 'quoted', "King Benjamin has this speech written down and sent out, because the crowd is too large for everyone to hear him. Most of chapter 3 repeats what an angel told Benjamin.", 'MOSIAH 2:8; MOSIAH 2:9; MOSIAH 3:2', by=M)
w('MOSIAH 4:1', 'MOSIAH 4:3', M, 'retell', "The narrator breaks in to describe how the crowd reacts to King Benjamin's words.", 'MOSIAH 4:1; MOSIAH 4:3', src=PN)
w('MOSIAH 4:4', 'MOSIAH 4:30', 'Benjamin', 'quoted', "King Benjamin gives what he calls “the remainder of my words,” which makes this part of the speech that Benjamin had written down.", 'MOSIAH 2:8; MOSIAH 4:4', by=M)
w('MOSIAH 5:1', 'MOSIAH 8:21', M, 'retell', "The narrator returns to tell how the people answer King Benjamin, how Mosiah becomes king, and how Ammon finds King Limhi. Benjamin's closing words in Mosiah 5:6-15 come as part of the story. The narrator speaks as “I” in Mosiah 8:1, saying only a few of Limhi's words are in the book.", 'MOSIAH 5:1; MOSIAH 6:1; MOSIAH 8:1', src=PN)
w('MOSIAH 9:1', 'MOSIAH 10:22', 'Zeniff', 'quoted', "Zeniff tells his own story as “I” from the first words of chapter 9 to the end of chapter 10. Zeniff finishes by saying that he is old, that he has given the kingdom to one of his sons, and that “I say no more.”", 'MOSIAH 9:1; MOSIAH 10:19; MOSIAH 10:22; MOSIAH 11:1', by=M)
w('MOSIAH 11:1', 'MOSIAH 22:16', M, 'retell', "Zeniff has stopped writing. Mosiah 11:1 repeats the handoff from Mosiah 10:22, but now an outsider tells it: “I … did confer the kingdom” becomes “Zeniff conferred the kingdom,” and the new king gets a name, Noah. The original heading of chapter 9 still treats these chapters as part of the record of Zeniff's people, but no verse says who kept that record after Zeniff. Alma the Elder is one known source, since Alma wrote down all of Abinadi's words. The narrator is most likely Mormon. Mosiah 21:35 promises to tell about a baptism “hereafter,” and the account comes in Mosiah 25:17-18, after the colony's story has ended. One narrator therefore covers both parts.", 'MOSIAH 10:22; MOSIAH 11:1; MOSIAH 17:4; MOSIAH 21:35; MOSIAH 25:5; MOSIAH 25:17; MOSIAH 25:18', src="The record of Zeniff's people, whose later writers the text does not name", sure='inferred')
w('MOSIAH 23:1', 'MOSIAH 24:25', M, 'retell', "The narrator turns to Alma the Elder's people and speaks as “I” in Mosiah 23:23. The older record behind these chapters is probably the account of Alma and his brethren that King Mosiah reads aloud in Mosiah 25:6. The text does not say who wrote that account.", 'MOSIAH 23:1; MOSIAH 23:23; MOSIAH 25:6', src='The account of Alma and his brethren')
w('MOSIAH 25:1', 'MOSIAH 29:4', M, 'retell', "The narrator brings the separate stories back together in Zarahemla. In Mosiah 28 the narrator makes two promises, to tell about the sons of Mosiah and to give the Jaredite record later. The first comes true in Alma 17-26. Moroni keeps the second in Ether. In Mosiah 26:33, Alma the Elder writes down what the Lord told him, which is the likely source of Mosiah 26:15-32.", 'MOSIAH 25:1; MOSIAH 28:9; MOSIAH 28:19; MOSIAH 28:20; MOSIAH 26:33', src=PN)
w('MOSIAH 29:5', 'MOSIAH 29:32', 'Mosiah II', 'quoted', "King Mosiah sends his people “a written word” proposing judges in place of kings, and the record copies it. The narrator then says that Mosiah wrote many more things than these.", 'MOSIAH 29:4; MOSIAH 29:5; MOSIAH 29:33', by=M)
w('MOSIAH 29:33', 'MOSIAH 29:47', M, 'retell', "The narrator sums up the rest of King Mosiah's letter and tells how the reign of the judges begins.", 'MOSIAH 29:33; MOSIAH 29:47', src=PN)
# ---- Alma ----
RA = 'The record of Alma the Younger'
w('ALMA 1:1', 'ALMA 5:2', M, 'retell', "The original heading says that the account follows the record of Alma, but the narrator speaks of Alma as “he.” The narrator adds a comment of his own as “I” in Alma 3:19.", 'ALMA 1:1; ALMA 3:19; ALMA 5:1; ALMA 44:24', src=RA)
w('ALMA 5:3', 'ALMA 5:62', AL, 'quoted', "Alma's sermon in Zarahemla comes “according to his own record.” The words are therefore Alma's own writing, copied into the later account.", 'ALMA 5:2; ALMA 5:3; ALMA 5:61', by=M)
w('ALMA 6:1', 'ALMA 6:8', M, 'retell', "The narrator tells how Alma sets the church in order and travels to Gideon.", 'ALMA 6:1; ALMA 6:8', src=RA)
w('ALMA 7:1', 'ALMA 7:27', AL, 'quoted', "Alma's sermon in Gideon takes up the whole chapter. The original heading says that the words come from Alma's own record.", 'ALMA 7:1; ALMA 7:27; ALMA 8:1', by=M)
w('ALMA 8:1', 'ALMA 8:32', M, 'retell', "The narrator follows Alma to Melek and Ammonihah and speaks of Alma as “he.”", 'ALMA 8:1; ALMA 8:32', src=RA)
w('ALMA 9:1', 'ALMA 9:34', AL, 'quoted', "Alma himself tells the story here, not just the sermon. Chapter 8 says what “he” did, and chapter 9 opens with “I, Alma.” Even the parts between speeches are in Alma's voice, such as “they stood forth to lay their hands on me.”", 'ALMA 9:1; ALMA 9:7; ALMA 9:31; ALMA 9:33', by=M)
w('ALMA 10:1', 'ALMA 11:46', M, 'retell', "Alma's own “I” does not carry over from chapter 9. The story now speaks of Alma by name, as in Alma 10:31 and 11:20. The section ends with “this is all that I have written,” and the “I” in that line is most likely Mormon. The narrator of Mosiah 8:1 makes the same kind of comment about King Limhi's words, and the narrator of Alma 15:18 says “as I said” while speaking of Alma by name. Alma remains possible, because no verse marks the change of writer. Amulek speaks most of the words in both chapters.", 'ALMA 9:33; ALMA 10:31; ALMA 11:20; ALMA 11:46; ALMA 15:18; MOSIAH 8:1', src=RA, sure='inferred')
w('ALMA 12:1', 'ALMA 28:14', M, 'retell', "The narrator tells the rest of the story at Ammonihah and then the long mission of the sons of Mosiah. The original headings trace both to the record of Alma. The narrator steps in as “I” at Alma 15:18 and 22:35 and closes with lessons that begin “thus we see.”", 'ALMA 12:1; ALMA 15:18; ALMA 17:1; ALMA 22:35; ALMA 28:8; ALMA 28:14', src=RA)
w('ALMA 29:1', 'ALMA 29:17', AL, 'quoted', "This chapter begins “O that I were an angel” with no name and no introduction. The speaker has a holy calling to preach, always remembers the captivity of his fathers, and rejoices for his brethren who have been to the land of Nephi. Alma fits every point. Alma 17:2 calls the sons of Mosiah Alma's brethren, and in Alma 36:29 Alma says that he has always remembered the same captivity.", 'ALMA 29:1; ALMA 29:12; ALMA 29:13; ALMA 29:14; ALMA 17:2; ALMA 36:29', by=M, sure='inferred')
w('ALMA 30:1', 'ALMA 35:16', M, 'retell', "The narrator tells of Korihor and the mission to the Zoramites. The sermons of Alma and Amulek in chapters 32 through 34 come as part of that story. At the end the narrator says “we have an account” of Alma's commandments to his sons, which come next.", 'ALMA 30:1; ALMA 31:1; ALMA 35:16', src=RA)
w('ALMA 36:1', 'ALMA 42:31', AL, 'quoted', "Alma speaks to his sons Helaman, Shiblon, and Corianton in turn. The narrator says that these commandments come “according to his own record,” meaning Alma's.", 'ALMA 35:16; ALMA 36:1; ALMA 38:1; ALMA 39:1', by=M)
w('ALMA 43:1', 'ALMA 44:24', M, 'retell', "The narrator says “I return to an account of the wars.” The last verse of chapter 44 marks the end of the record of Alma.", 'ALMA 43:3; ALMA 44:24', src=RA)
RH = 'The record of Helaman'
w('ALMA 45:1', 'ALMA 54:4', M, 'retell', "The source changes here, but the narrator does not. The original heading of chapter 45 says that the account now follows the record that Helaman kept. The narrator speaks as “I” in Alma 53:10.", 'ALMA 44:24; ALMA 45:19; ALMA 53:10; ALMA 54:4', src=RH)
w('ALMA 54:5', 'ALMA 54:14', 'Moroni (chief captain)', 'quoted', "Captain Moroni writes this letter to Ammoron, the king of the Lamanites, about trading prisoners.", 'ALMA 54:4; ALMA 54:5; ALMA 54:14', by=M)
w('ALMA 54:15', 'ALMA 54:15', M, 'retell', "One verse of narration separates the two letters.", 'ALMA 54:15', src=RH)
w('ALMA 54:16', 'ALMA 54:24', 'Ammoron', 'quoted', "King Ammoron answers Captain Moroni's letter. Ammoron is one of two enemies of the Nephites whose own writing appears in the book. Giddianhi, in 3 Nephi 3, is the other.", 'ALMA 54:15; ALMA 54:16; ALMA 54:24; 3 NEPHI 3:10', by=M)
w('ALMA 55:1', 'ALMA 56:1', M, 'retell', "The narrator tells how Captain Moroni frees the prisoners at Gid, and then introduces a letter from Helaman.", 'ALMA 55:1; ALMA 56:1', src=RH)
w('ALMA 56:2', 'ALMA 58:41', 'Helaman', 'quoted', "Helaman's letter to Captain Moroni fills almost three chapters, the longest letter in the book. The letter begins partway through Alma 56:2. In Alma 57:30-35, Helaman quotes a report from an officer named Gid, and the “we” in those verses is Gid's.", 'ALMA 56:2; ALMA 56:9; ALMA 57:30; ALMA 57:36; ALMA 58:41', by=M)
w('ALMA 59:1', 'ALMA 59:13', M, 'retell', "The narrator tells how Captain Moroni receives Helaman's letter, loses the city of Nephihah, and grows angry with the government.", 'ALMA 59:1; ALMA 59:13', src=RH)
w('ALMA 60:1', 'ALMA 60:36', 'Moroni (chief captain)', 'quoted', "Captain Moroni writes an angry letter to Pahoran, the chief judge. The narrator introduces it, and the letter begins partway through the first verse.", 'ALMA 60:1; ALMA 60:34; ALMA 60:36', by=M)
w('ALMA 61:1', 'ALMA 61:1', M, 'retell', "One verse of narration introduces the reply.", 'ALMA 61:1', src=RH)
w('ALMA 61:2', 'ALMA 61:21', 'Pahoran', 'quoted', "Pahoran, the chief judge, answers Captain Moroni without anger and signs off as he closes his letter.", 'ALMA 61:1; ALMA 61:2; ALMA 61:21', by=M)
w('ALMA 62:1', 'ALMA 63:17', M, 'retell', "The narrator finishes the war. Helaman dies in Alma 62:52, and his brother Shiblon takes over the sacred records, so Helaman cannot be the source for chapter 63. The last verse names Alma, Helaman, and Shiblon together.", 'ALMA 62:1; ALMA 62:52; ALMA 63:1; ALMA 63:17', src='The records of Helaman and then Shiblon')
# ---- Helaman ----
HS = 'The records of Helaman (son of Helaman) and his sons'
w('HELAMAN 1:1', 'HELAMAN 11:38', M, 'retell', "The book carries Helaman's name because his records and those of his sons stand behind it, but a later narrator tells the story. In Helaman 2:14 the narrator separates “the account which I have written” from the book of Nephi it came from. Helaman 3:16 also looks ahead to a time when the Nephites are destroyed, which no writer of Helaman's day would have seen.", 'HELAMAN 2:14; HELAMAN 3:16; HELAMAN 3:17; HELAMAN 16:25', src=HS)
w('HELAMAN 12:1', 'HELAMAN 12:26', M, 'own', "The story stops for a whole chapter while the narrator reflects on how quickly people forget God. The narrator says “I would that all men might be saved” but gives no name. Mormon is the narrator on both sides of the chapter, and nothing marks a change of voice.", 'HELAMAN 12:1; HELAMAN 12:25; HELAMAN 12:26', sure='inferred')
w('HELAMAN 13:1', 'HELAMAN 16:25', M, 'retell', "The prophecy of Samuel fills most of these chapters, and the narrator reports it as speech. The text never says who wrote Samuel's words down. Helaman 14:1 adds that Samuel said much more than the book could hold.", 'HELAMAN 13:2; HELAMAN 13:5; HELAMAN 14:1; HELAMAN 16:25', src=HS)
# ---- 3 Nephi ----
RN = 'The record of Nephi (the disciple)'
w('3 NEPHI 1:1', '3 NEPHI 3:1', M, 'retell', "Nephi keeps the records after his father leaves, and the book has his name. The narrator is someone else, and names himself as Mormon in 3 Nephi 5:12.", '3 NEPHI 1:2; 3 NEPHI 1:3; 3 NEPHI 5:10; 3 NEPHI 5:12', src=RN)
w('3 NEPHI 3:2', '3 NEPHI 3:10', 'Giddianhi', 'quoted', "Giddianhi, the leader of the robbers, writes to Lachoneus, the governor, and demands that the Nephites surrender.", '3 NEPHI 3:1; 3 NEPHI 3:5; 3 NEPHI 3:10', by=M)
w('3 NEPHI 3:11', '3 NEPHI 5:7', M, 'retell', "The narrator tells of the war with the robbers and the peace after it.", '3 NEPHI 3:11; 3 NEPHI 5:7', src=RN)
w('3 NEPHI 5:8', '3 NEPHI 5:26', M, 'own', "Mormon steps out of the story to introduce himself and explain how he works. Mormon says that he makes his record from the accounts of those who came before him, starting with the time Lehi left Jerusalem. This passage is the strongest evidence that the unnamed narrator from Mosiah on is Mormon.", '3 NEPHI 5:10; 3 NEPHI 5:12; 3 NEPHI 5:15; 3 NEPHI 5:16; 3 NEPHI 5:19')
w('3 NEPHI 6:1', '3 NEPHI 10:13', M, 'retell', "Mormon returns to the story. In 3 Nephi 8:1 Mormon vouches for the man who kept the older record, calling him “a just man.”", '3 NEPHI 5:19; 3 NEPHI 6:1; 3 NEPHI 8:1; 3 NEPHI 8:2', src=RN)
w('3 NEPHI 10:14', '3 NEPHI 10:19', M, 'own', "The narrator speaks straight to the reader about prophecy and then says “I make an end of my sayings.” The narrator gives no name here, but Mormon uses the same words in 3 Nephi 26:12, where he does name himself.", '3 NEPHI 10:14; 3 NEPHI 10:18; 3 NEPHI 10:19; 3 NEPHI 26:12', sure='inferred')
w('3 NEPHI 11:1', '3 NEPHI 21:29', M, 'retell', "Mormon retells the visit of Jesus. Jesus tells the disciples to write down what he says, and Mormon later explains that the plates of Nephi held more of these teachings than his own book does.", '3 NEPHI 16:4; 3 NEPHI 23:4; 3 NEPHI 26:7; 3 NEPHI 26:8', src=RN)
w('3 NEPHI 22:1', '3 NEPHI 22:17', 'Isaiah', 'quoted', "Jesus quotes this chapter as something already “written.” Right after it, Jesus tells the people to study the words of Isaiah.", '3 NEPHI 22:1; 3 NEPHI 23:1', by=M)
w('3 NEPHI 23:1', '3 NEPHI 23:14', M, 'retell', "Mormon tells how Jesus looks over Nephi's record, finds that something is missing, and has it added.", '3 NEPHI 23:7; 3 NEPHI 23:11; 3 NEPHI 23:13', src=RN)
w('3 NEPHI 24:1', '3 NEPHI 25:6', 'Malachi', 'quoted', "Jesus has the disciples write down words that the Father gave to Malachi, because the Nephites did not have them. The quotation begins partway through the first verse.", '3 NEPHI 24:1; 3 NEPHI 26:2', by=M)
w('3 NEPHI 26:1', '3 NEPHI 26:5', M, 'retell', "Mormon sums up how Jesus explained all things to the people.", '3 NEPHI 26:1; 3 NEPHI 26:3', src=RN)
w('3 NEPHI 26:6', '3 NEPHI 26:13', M, 'own', "Mormon explains why the book leaves out most of what Jesus taught: Mormon was about to write it all, but the Lord told him not to.", '3 NEPHI 26:8; 3 NEPHI 26:11; 3 NEPHI 26:12')
w('3 NEPHI 26:14', '3 NEPHI 28:23', M, 'retell', "Mormon returns to the story and follows the disciples, including the three who will not die.", '3 NEPHI 26:14; 3 NEPHI 27:23; 3 NEPHI 28:18', src=RN)
w('3 NEPHI 28:24', '3 NEPHI 30:2', M, 'own', "Mormon speaks for himself to the end of the book. Mormon says that he has met the three disciples, and later adds an answer he received after first writing about them. Chapter 30 is a message from Jesus Christ that Mormon says he was commanded to write.", '3 NEPHI 28:24; 3 NEPHI 28:26; 3 NEPHI 28:37; 3 NEPHI 30:1')
# ---- 4 Nephi, Mormon ----
w('4 NEPHI 1:1', '4 NEPHI 1:49', M, 'retell', "Mormon covers almost three hundred years in one chapter and names himself in verse 23. Four men kept the record behind it: Nephi, his son Amos, that Amos's son (also named Amos), and Ammaron.", '4 NEPHI 1:19; 4 NEPHI 1:21; 4 NEPHI 1:23; 4 NEPHI 1:47; 4 NEPHI 1:49', src='The records of Nephi, Amos, the second Amos, and Ammaron')
w('MORMON 1:1', 'MORMON 7:10', M, 'own', "Mormon writes about his own lifetime, from age ten to the last battle at Cumorah. Mormon had also written a fuller account on the plates of Nephi.", 'MORMON 1:1; MORMON 2:18; MORMON 6:1; MORMON 7:1')
w('MORMON 8:1', 'MORMON 9:37', MO, 'own', "The book keeps Mormon's name, but the writer is now his son Moroni. Moroni reports that Mormon was killed after the battle at Cumorah.", 'MORMON 8:1; MORMON 8:3; MORMON 8:13')
# ---- Ether ----
RE = 'The 24 plates of Ether'
w('ETHER 1:1', 'ETHER 1:6', MO, 'own', "Moroni introduces the book of Ether, explains where it comes from, and says that he is giving only part of it. Moroni names Ether as the author of the older record.", 'ETHER 1:1; ETHER 1:2; ETHER 1:5; ETHER 1:6')
w('ETHER 1:7', 'ETHER 3:28', MO, 'retell', "Moroni retells the Jaredite record, with short comments of his own along the way, such as the warning in Ether 2:9-12. King Mosiah had translated the 24 plates long before. The text does not say whether Moroni worked from that translation.", 'ETHER 1:2; ETHER 2:13; ETHER 3:17; MOSIAH 28:17', src=RE)
w('ETHER 4:1', 'ETHER 6:1', MO, 'own', "Moroni leaves the story to tell what he has written, sealed up, and hidden. Most of the first verse still belongs to the older story, and Ether 4:6-19 gives the Lord's words to Moroni.", 'ETHER 4:4; ETHER 4:5; ETHER 5:1; ETHER 6:1')
w('ETHER 6:2', 'ETHER 8:18', MO, 'retell', "Moroni returns to the story with the voyage of the Jaredites and their first kings.", 'ETHER 6:1; ETHER 6:2; ETHER 8:18', src=RE)
w('ETHER 8:19', 'ETHER 8:26', MO, 'own', "Moroni warns future readers about secret combinations and says why he will not describe their oaths.", 'ETHER 8:20; ETHER 8:26')
w('ETHER 9:1', 'ETHER 12:5', MO, 'retell', "Moroni picks up the record again and follows the Jaredite kings down to the days of Ether.", 'ETHER 9:1; ETHER 12:1', src=RE)
w('ETHER 12:6', 'ETHER 12:41', MO, 'own', "Moroni reflects on faith, worries about his weakness in writing, and says goodbye. Moroni then goes on to write one more part of the record.", 'ETHER 12:6; ETHER 12:23; ETHER 12:38; ETHER 13:1')
w('ETHER 13:1', 'ETHER 15:33', MO, 'retell', "Moroni finishes the story of the Jaredites. The older record had an eyewitness: Ether watched the last wars from “the cavity of a rock” and wrote the rest of his record there. Moroni says that he has not written “the hundredth part” of it.", 'ETHER 13:1; ETHER 13:13; ETHER 13:14; ETHER 15:33', src=RE)
w('ETHER 15:34', 'ETHER 15:34', 'Ether', 'quoted', "Moroni ends by copying the last words that Ether wrote. This verse is the only one in the book set apart as Ether's own writing.", 'ETHER 15:33; ETHER 15:34', by=MO)
# ---- Moroni ----
w('MORONI 1:1', 'MORONI 7:1', MO, 'own', "Moroni did not expect to write more, but he is still alive and adds a few things. Chapters 2 through 5 record words and prayers used in the church, which Moroni introduces in short titles.", 'MORONI 1:1; MORONI 1:4; MORONI 6:1; MORONI 7:1')
w('MORONI 7:2', 'MORONI 7:48', M, 'quoted', "The writer of the book is Moroni, but the “I” in this chapter is his father. Moroni writes down a sermon that Mormon gave in the synagogue.", 'MORONI 7:1; MORONI 7:2', by=MO)
w('MORONI 8:1', 'MORONI 8:30', M, 'quoted', "Moroni copies a letter that Mormon sent him soon after Moroni was called to the ministry. Verse 1 is Moroni's introduction.", 'MORONI 8:1; MORONI 8:2; MORONI 8:6', by=MO)
w('MORONI 9:1', 'MORONI 9:26', M, 'quoted', "Moroni copies a second letter from Mormon. The chapter opens with no introduction, but the writer calls Moroni “my beloved son,” and the original heading names Mormon.", 'MORONI 9:1; MORONI 9:7; MORONI 9:25', by=MO)
w('MORONI 10:1', 'MORONI 10:34', MO, 'own', "Moroni writes the last chapter in his own name, seals up the records, and says goodbye.", 'MORONI 10:1; MORONI 10:2; MORONI 10:34')


def build(parsed, people):
    """Check the entries against the text and return them ready for the page."""
    order = [f"{k.replace('|', ' ')}:{v[0]}" for k, vs in parsed.items() for v in vs]
    pos = {r: i for i, r in enumerate(order)}
    last = {k.replace('|', ' '): vs[-1][0] for k, vs in parsed.items()}
    text = {f"{k.replace('|', ' ')}:{v[0]}": v[1] for k, vs in parsed.items() for v in vs}
    nxt, out = 0, []
    typo = lambda s: s and re.sub(r"(?<=\w)'|'(?=\w)", '’', s)
    for x in W:
        i, j = pos[x['a']], pos[x['b']]
        if i != nxt: raise SystemExit(f"writers: {x['a']} should start at {order[nxt]}")
        if j < i: raise SystemExit(f"writers: {x['a']} runs backward")
        nxt = j + 1
        ba, ca, va = re.match(r'(.*) (\d+):(\d+)$', x['a']).groups()
        bb, cb, vb = re.match(r'(.*) (\d+):(\d+)$', x['b']).groups()
        if ba != bb: raise SystemExit(f"writers: {x['a']} crosses into another book")
        for n in x['who'] + [x['by']] * bool(x['by']):
            if n not in people: raise SystemExit(f'writers: {n} is not on the Individuals list')
        for r in x['v']:
            if r not in pos: raise SystemExit(f'writers: no verse {r}')
        # an "own" passage must hold the first person somewhere
        if x['kind'] == 'own' and not any(re.search(r"\b(I|my|me|we|our)\b", text[order[n]]) for n in range(i, j + 1)): raise SystemExit(f"writers: no first person in {x['a']}")
        out.append(dict(book=ba, a=f'{ca}:{va}', b=f'{cb}:{vb}', full=va == '1' and int(vb) == last[f'{bb} {cb}'], n=j - i + 1,
                        who=x['who'], kind=x['kind'], note=typo(x['note']), v=x['v'], by=x['by'], src=typo(x['src']), sure=x['sure']))
    if nxt != len(order): raise SystemExit(f'writers: nothing covers {order[nxt]}')
    return out
