"""Who is speaking: every speech or prayer that one person carries on for three or more verses.

s(book, range, who, note)
  range  first to last verse; the first verse may begin with the narrator introducing the speech, and the last may end with the narrator
  who    a name on the Individuals list where there is one, or a description such as “An angel”
Letters are written, not spoken, so they are in cons_writers.py. Conversations with shorter turns stay with the narrator.
A prophet who gives the Lord's words, or anyone else who quotes another person, is still the speaker.
Speeches inside quoted scripture (Isaiah, Malachi, and the allegory of Zenos) are not divided.
"""
import re

S = []


def s(book, rng, who, note):
    c1, v1, c2, v2 = re.match(r'(\d+):(\d+)-(?:(\d+):)?(\d+)$', rng).groups()
    S.append(dict(book=book, a=f'{c1}:{v1}', b=f'{c2 or c1}:{v2}', who=who, note=note))


LORD, ANGEL, JC, AY, NH = 'The Lord', 'An angel', 'Jesus Christ', 'Alma the Younger', 'Nephi (son of Helaman)'
b = '1 NEPHI'
s(b, '2:19-24', LORD, "The Lord promises Nephi that he will rule over his brothers and be led to a land of promise.")
s(b, '3:2-6', 'Lehi', "Lehi tells Nephi about the dream that sends the brothers back to Jerusalem for the plates of brass.")
s(b, '3:15-20', 'Nephi', "Nephi persuades his brothers not to give up on the plates of brass.")
s(b, '4:1-3', 'Nephi', "Nephi urges his brothers to try again after Laban drives them away.")
s(b, '7:8-15', 'Nephi', "Nephi answers the rebellion on the way back from Jerusalem with Ishmael's family.")
s(b, '8:2-28', 'Lehi', "Lehi tells his family his dream of the tree. Nephi takes over the telling in 1 Nephi 8:29.")
s(b, '12:8-10', ANGEL, "The angel explains the twelve disciples that Nephi sees in his vision.")
s(b, '12:16-18', ANGEL, "The angel explains the river, the mists of darkness, and the great building from Lehi's dream.")
s(b, '13:23-33', ANGEL, "The angel explains the book that Nephi sees among the Gentiles. The speech begins partway through the first verse.")
s(b, '13:34-37', ANGEL, "The angel gives the words of the Lamb of God about a remnant of Lehi's family and a record that will come to light.")
s(b, '13:40-14:7', ANGEL, "The angel speaks of the last records and the choice before the Gentiles. The speech runs across the chapter break.")
s(b, '14:20-26', ANGEL, "The angel tells Nephi that an apostle of the Lamb will write the rest of the vision.")
s(b, '15:10-18', 'Nephi', "Nephi explains to his brothers what Lehi meant by the olive tree.")
s(b, '15:32-36', 'Nephi', "Nephi explains the river in Lehi's dream and the final judgment.")
s(b, '17:12-14', LORD, "The Lord promises to be a light to the family in the wilderness. Nephi reports the words, and narrates in between.")
s(b, '17:19-22', "Nephi's brothers", "Nephi's brothers mock his plan to build a ship and defend the people of Jerusalem.")
s(b, '17:23-47', 'Nephi', "Nephi answers his brothers with the story of Moses and the children of Israel.")
s(b, '19:24-21:26', 'Nephi', "Nephi reads two chapters of Isaiah aloud to his brothers after a one-verse introduction.")
s(b, '22:2-31', 'Nephi', "Nephi explains the Isaiah chapters after his brothers ask what they mean.")
b = '2 NEPHI'
s(b, '1:4-32', 'Lehi', "Lehi speaks to all his sons near the end of his life, and then to Zoram.")
s(b, '2:1-30', 'Lehi', "Lehi blesses his son Jacob and teaches about the fall, choice, and redemption.")
s(b, '3:1-25', 'Lehi', "Lehi blesses his youngest son, Joseph. Much of the blessing quotes a prophecy of Joseph who was sold into Egypt.")
s(b, '4:3-7', 'Lehi', "Lehi blesses the children of Laman.")
s(b, '6:2-10:25', 'Jacob', "Jacob preaches to the people of Nephi over two days. In chapters 7 and 8 he reads aloud from Isaiah.")
s(b, '27:20-23', LORD, "Nephi gives the words that the Lord will one day speak to a man who is “not learned.”")
s(b, '27:25-35', LORD, "Nephi gives the words that the Lord will speak to the one who reads the book.")
s(b, '28:30-29:14', LORD, "Nephi gives the Lord's words about those who say they have enough scripture. The speech runs across the chapter break.")
s('JACOB', '2:2-3:11', 'Jacob', "Jacob preaches at the temple against pride and against taking many wives. Jacob is also the writer.")
b = 'MOSIAH'
s(b, '1:3-7', 'Benjamin', "King Benjamin teaches his sons why the plates of brass matter.")
s(b, '1:10-14', 'Benjamin', "King Benjamin tells his son Mosiah to gather the people and says that Mosiah will be king.")
s(b, '2:9-3:27', 'Benjamin', "King Benjamin speaks to his people from a tower. Beginning in Mosiah 3:3, he repeats the words of an angel.")
s(b, '4:4-30', 'Benjamin', "King Benjamin speaks again after the people fall to the earth and ask for forgiveness.")
s(b, '5:2-5', 'The people of King Benjamin', "The people answer King Benjamin “with one voice” and agree to a covenant.")
s(b, '5:6-15', 'Benjamin', "King Benjamin accepts the people's covenant and gives them the name of Christ.")
s(b, '7:9-11', 'Limhi', "King Limhi questions Ammon, whose party his guards have captured.")
s(b, '7:18-33', 'Limhi', "King Limhi tells his people that help has come and explains why they fell into bondage.")
s(b, '8:7-12', 'Limhi', "King Limhi tells Ammon about the search party that found 24 gold plates.")
s(b, '8:13-18', 'Ammon (the explorer)', "Ammon explains that King Mosiah can translate the plates because he is a seer.")
s(b, '8:19-21', 'Limhi', "King Limhi praises God when he hears that the plates can be translated.")
s(b, '11:20-25', 'Abinadi', "Abinadi gives his first warning to the people of King Noah in the Lord's words.")
s(b, '12:1-8', 'Abinadi', "Abinadi comes back in disguise after two years and warns the people again. The narrator closes the last verse.")
s(b, '12:9-16', "King Noah's people", "The people who captured Abinadi bring him to King Noah and accuse him.")
s(b, '12:20-24', "One of King Noah's priests", "A priest asks Abinadi what a passage of scripture means. The text does not name the priest.")
s(b, '12:25-27', 'Abinadi', "Abinadi turns the question back on the priests.")
s(b, '12:29-31', 'Abinadi', "Abinadi asks the priests why they do not keep the law of Moses that they teach.")
s(b, '12:33-37', 'Abinadi', "Abinadi begins reciting the commandments given to Moses.")
s(b, '13:7-24', 'Abinadi', "Abinadi goes on after King Noah's men fail to seize him, and he reads the rest of the commandments.")
s(b, '13:25-15:31', 'Abinadi', "Abinadi teaches the priests about the law of Moses and about Christ. In chapter 14 he quotes Isaiah.")
s(b, '16:1-15', 'Abinadi', "Abinadi stretches out his hand and finishes his message.")
s(b, '17:15-19', 'Abinadi', "Abinadi gives his last words as he is put to death.")
s(b, '18:8-10', 'Alma the Elder', "Alma invites the people at the waters of Mormon to be baptized.")
s(b, '20:17-22', 'Gideon', "Gideon tells King Limhi who really carried off the daughters of the Lamanites.")
s(b, '22:5-8', 'Gideon', "Gideon gives King Limhi a plan of escape.")
s(b, '23:7-14', 'Alma the Elder', "Alma explains to his people why he will not be their king.")
s(b, '26:15-32', LORD, "The Lord tells Alma the Elder how to judge members of the church who sin. Alma writes the words down afterward (Mosiah 26:33).")
s(b, '27:13-16', ANGEL, "An angel stops Alma the Younger and the sons of Mosiah.")
s(b, '27:24-31', AY, "Alma speaks for the first time after two days and two nights of prayer for him, and says that he has been redeemed.")
b = 'ALMA'
s(b, '1:12-14', AY, "Alma, as chief judge, sentences Nehor.")
s(b, '5:3-62', AY, "Alma preaches to the church in Zarahemla.")
s(b, '7:1-27', AY, "Alma preaches to the church in Gideon.")
s(b, '8:14-17', ANGEL, "An angel comforts Alma and sends him back to Ammonihah.")
s(b, '8:23-26', AY, "Alma tells Amulek who he is and why he has come.")
s(b, '9:8-30', AY, "Alma warns the people of Ammonihah. Alma is also the writer of this chapter.")
s(b, '10:2-11', 'Amulek', "Amulek introduces himself and supports what Alma has said.")
s(b, '10:17-23', 'Amulek', "Amulek answers the lawyers who are trying to trap him. The narrator opens the first verse.")
s(b, '10:25-27', 'Amulek', "Amulek defends himself against the charge that he spoke against the law.")
s(b, '11:23-25', 'Amulek', "Amulek refuses the money that Zeezrom offers him.")
s(b, '11:39-45', 'Amulek', "Amulek teaches Zeezrom about the resurrection.")
s(b, '12:3-6', AY, "Alma tells Zeezrom that his plan is known.")
s(b, '12:9-18', AY, "Alma answers Zeezrom's question about the resurrection and the judgment.")
s(b, '12:22-13:20', AY, "Alma answers Antionah's question about Adam and teaches about the priesthood. The speech runs across the chapter break.")
s(b, '13:21-30', AY, "Alma calls on the people of Ammonihah to repent.")
s(b, '24:7-16', 'Anti-Nephi-Lehi', "The king of the converted Lamanites asks his people to bury their weapons. The verses just before call him only “their king,” and Alma 24:3 gives his name.")
s(b, '26:1-9', 'Ammon', "Ammon rejoices with his brothers over their mission.")
s(b, '26:11-37', 'Ammon', "Ammon answers his brother Aaron, who worries that he is boasting.")
s(b, '27:22-24', 'The people of Zarahemla', "The voice of the people offers the land of Jershon to the converted Lamanites.")
s(b, '30:13-16', 'Korihor', "Korihor preaches that there will be no Christ. In the next verses the narrator sums up the rest of what Korihor taught.")
s(b, '30:23-28', 'Korihor', "Korihor answers Giddonah, the high priest in Gideon.")
s(b, '30:32-35', AY, "Alma denies that he preaches for money.")
s(b, '30:39-42', AY, "Alma testifies to Korihor that there is a God.")
s(b, '31:15-18', 'The Zoramites', "The Zoramites each say this same prayer from a high stand.")
s(b, '31:26-35', AY, "Alma prays for the Zoramites after hearing their prayer.")
s(b, '32:8-43', AY, "Alma teaches the poor among the Zoramites about faith.")
s(b, '33:2-23', AY, "Alma answers the Zoramites' question about how to begin, quoting Zenos and Zenock.")
s(b, '34:2-41', 'Amulek', "Amulek follows Alma and teaches the Zoramites about the atonement and prayer.")
s(b, '36:1-37:47', AY, "Alma speaks to his son Helaman, tells of his own conversion, and hands over the records.")
s(b, '38:1-15', AY, "Alma speaks to his son Shiblon.")
s(b, '39:1-42:31', AY, "Alma speaks to his son Corianton.")
s(b, '44:1-7', 'Moroni (chief captain)', "Captain Moroni offers peace to Zerahemnah if his men give up their weapons.")
s(b, '45:8-14', AY, "Alma blesses his son Helaman and gives a prophecy about the end of the Nephites.")
s(b, '46:23-27', 'Moroni (chief captain)', "Captain Moroni compares his people to the coat of Joseph and quotes the words of Jacob.")
s(b, '57:30-35', 'Gid', "Gid reports to Helaman on the prisoners who tried to escape. Helaman copies the report into his letter.")
b = 'HELAMAN'
s(b, '5:6-12', 'Helaman (son of Helaman)', "Helaman teaches his sons Nephi and Lehi. The narrator recalls the words after Helaman's death.")
s(b, '7:7-9', NH, "Nephi mourns over the wickedness of his people.")
s(b, '7:13-29', NH, "Nephi speaks from the tower in his garden to the crowd that has gathered.")
s(b, '8:7-9', 'Some of the people', "Some in the crowd defend Nephi. The narrator opens the first verse.")
s(b, '8:11-28', NH, "Nephi speaks again, names earlier prophets, and announces that the chief judge has been murdered.")
s(b, '9:21-36', NH, "Nephi answers his accusers and tells them how to find the murderer.")
s(b, '10:4-11', LORD, "The Lord gives Nephi power because he has served without growing weary.")
s(b, '11:10-16', NH, "Nephi asks the Lord to end the famine.")
s(b, '13:5-39', 'Samuel the Lamanite', "Samuel begins his prophecy from the city wall. Long parts of it give the Lord's words.")
s(b, '14:2-31', 'Samuel the Lamanite', "Samuel gives the signs of Christ's birth and death.")
s(b, '15:1-17', 'Samuel the Lamanite', "Samuel compares the Nephites with the Lamanites and finishes his prophecy.")
s(b, '16:16-21', 'The unbelievers', "People who doubt Samuel's prophecy explain why. The narrator breaks in once, in verse 17.")
b = '3 NEPHI'
s(b, '9:2-22', JC, "A voice speaks to all the people in the darkness and gives its name in 3 Nephi 9:15.")
s(b, '10:4-7', JC, "The same voice speaks again after hours of silence.")
s(b, '11:22-41', JC, "Jesus teaches Nephi and the others he has called how to baptize. The speech begins partway through the first verse.")
s(b, '12:1-13:24', JC, "Jesus teaches the crowd. The speech runs across the chapter break.")
s(b, '13:25-34', JC, "Jesus turns to the twelve and tells them not to worry about food and clothing.")
s(b, '14:1-27', JC, "Jesus turns back to the crowd.")
s(b, '15:3-10', JC, "Jesus explains that he has fulfilled the law of Moses.")
s(b, '15:12-16:20', JC, "Jesus tells the twelve about his other sheep and about the Gentiles.")
s(b, '17:1-4', JC, "Jesus tells the crowd to go home and think about what he has said.")
s(b, '17:6-8', JC, "Jesus decides to stay longer and asks for the sick to be brought to him.")
s(b, '18:5-7', JC, "Jesus explains the bread to the disciples.")
s(b, '18:10-16', JC, "Jesus explains the wine to the disciples.")
s(b, '18:18-25', JC, "Jesus tells the crowd to pray always.")
s(b, '18:27-35', JC, "Jesus tells the disciples not to let anyone take part unworthily.")
s(b, '19:20-23', JC, "Jesus prays to the Father for his disciples.")
s(b, '20:10-23:5', JC, "Jesus speaks of the covenant with Israel. In chapter 22 he quotes Isaiah.")
s(b, '24:1-25:6', JC, "Jesus gives the Nephites the words that the Father gave to Malachi.")
s(b, '27:4-33', JC, "Jesus tells the disciples what to call the church and explains his gospel.")
s(b, '28:6-11', JC, "Jesus grants the wish of the three disciples who want to stay on the earth.")
s('MORMON', '1:2-4', 'Ammaron', "Ammaron tells the ten-year-old Mormon where the records are hidden and what to do with them.")
s('MORMON', '6:17-22', 'Mormon', "Mormon mourns for his people after the last battle. Mormon is also the writer.")
b = 'ETHER'
s(b, '1:41-43', LORD, "The Lord answers the brother of Jared's prayer and promises to lead his people to a choice land.")
s(b, '2:23-25', LORD, "The Lord asks the brother of Jared how he wants to light the vessels.")
s(b, '3:2-5', 'The brother of Jared', "The brother of Jared asks the Lord to touch the stones and make them shine.")
s(b, '3:13-16', LORD, "The Lord shows himself to the brother of Jared and gives his name, Jesus Christ, in Ether 3:14.")
s(b, '3:21-24', LORD, "The Lord tells the brother of Jared to write what he has seen and seal it up.")
s(b, '4:6-19', LORD, "The Lord speaks to Moroni about when the sealed record will come out.")
s(b, '12:23-25', 'Moroni (son of Mormon)', "Moroni tells the Lord that he fears readers will mock his weak writing.")
s(b, '12:26-28', LORD, "The Lord answers Moroni's worry about weakness.")
s(b, '12:29-35', 'Moroni (son of Mormon)', "Moroni answers the Lord with thoughts on faith, hope, and charity.")
s('MORONI', '7:2-48', 'Mormon', "Mormon preaches in the synagogue on faith, hope, and charity. His son Moroni records the sermon.")


def build(parsed, people):
    """Check every speech against the text; add the verse before and after so the page can show where each one starts and stops."""
    order = [f"{k.replace('|', ' ')}:{v[0]}" for k, vs in parsed.items() for v in vs]
    pos = {r: i for i, r in enumerate(order)}
    text = {f"{k.replace('|', ' ')}:{v[0]}": v[1] for k, vs in parsed.items() for v in vs}
    last, out = -1, []
    for x in S:
        i, j = pos[f"{x['book']} {x['a']}"], pos[f"{x['book']} {x['b']}"]
        if i <= last: raise SystemExit(f"speakers: {x['book']} {x['a']} overlaps the speech before it or is out of order")
        if j - i < 2: raise SystemExit(f"speakers: {x['book']} {x['a']} is shorter than three verses")
        last = j
        # a verse in which the narrator introduces the words belongs with the start of the speech
        intro = re.search(r':\s*$', text[order[i - 1]]) is not None
        typo = lambda t: re.sub(r"(?<=\w)'|'(?=\w)", '’', t)
        out.append(dict(x, who=typo(x['who']), note=typo(x['note']), n=j - i + 1, p=x['who'] in people, start=[order[i - 1]] * intro + [order[i]], end=[order[j], order[j + 1]]))
    return out
