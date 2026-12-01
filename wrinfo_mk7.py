#An implementation of the MK7 WR info command using user input. Thanks to Jimmy for helping me with this.
import pandas as pd

#The below variable was adapted from Jimmy's WRless parts script
wr_data = pd.read_csv(
    "https://mkwrs.com/data/mk7_wrs.csv", encoding='utf-8',
    names=['wr_id', 'player', 'date', 'track', 'time',
           'track_id', 'country', 'link', 'coins', 'shrooms',
           'vehicle', 'tire', 'is_current', 'glider', 'duration',
           'character', 'lap1', 'lap2', 'lap3', 'controls',
           'note', 'video_status', 'backup_video'],
    header=None
)
wr_data = wr_data.sort_values(by=['wr_id'])

#Dictionary of track abbreviations
abbrevKey = {
  "TC":   1,"DH":    2,"CCL":  3,"SGB":  4,
  "WL":   5,"MC":    6,"MP":   7,"RRM":  8,
  "PPS":  9,"WS":   10,"NBC": 11,"MW":  12,
  "DKJ": 13,"RIW":  14,"BC":  15,"RR":  16,
  "RLR": 17,"RBC1": 18,"RMG": 19,"RLM": 20,
  "RKTB":21,"RMC2": 22,"RCM": 23,"RWP": 24,
  "RKD": 25,"RDKP": 26,"RDC": 27,"RMT": 28,
  "RKC": 29,"RDDJ": 30,"RAF": 31,"RRR": 32,
  "TCG":  1001,"DHG":  1002,"CCLG": 1003,"SGBG": 1004,
  "WLG":  1005,"MCG":  1006,"MPG":  1007,"RRMG": 1008,
  "PPSG": 1009,"WSG":  1010,"NBCG": 1011,"MWG":  1012,
  "DKJG": 1013,"RIWG": 1014,"BCG":  1015,"RRG":  1016,
  "RLRG": 1017,"RBC1G":1018,"RMGG": 1019,"RLMG": 1020,
  "RKTBG":1021,"RMC2G":1022,"RCMG": 1023,"RWPG": 1024,
  "RKDG": 1025,"RDKPG":1026,"RDCG": 1027,"RMTG": 1028,
  "RKCG": 1029,"RDDJG":1030,"RAFG": 1031,"RRRG": 1032,
}

#Find the WR based on input
def findWR(dictID):
    targetTime = wr_data.loc[(wr_data.track_id == dictID) & (wr_data.is_current == 1)]
    return targetTime.iloc[0]

#Check if the WR is tied and store it. Currently only works for 2-way ties
def findTiedWR(dictID):
    wr1 = findWR(dictID)
    targetTime0 = wr_data.loc[(wr_data.track_id == dictID) & (wr_data.is_current == 1) & (wr_data.wr_id != wr1[0])]
    if not targetTime0.empty:
        return targetTime0.iloc[0]
    else:
        return targetTime0

#Displaying the time correctly
def createTime(wr):
    timeValueStr = str(wr[4])
    len_tVS = len(timeValueStr)

    minStr = timeValueStr[0:(len_tVS // 2)]
    msDisplay = timeValueStr[(len_tVS // 2):len_tVS]
    
    minInt = int(minStr)
    minDivInt = minInt // 60
    secModInt = minInt % 60
    if secModInt < 10:
        secDisplay = "0" + str(secModInt)
    else:
        secDisplay = str(secModInt)

    return str(minDivInt) + ":" + secDisplay + "." + msDisplay

#Handling video link (in case there isn't one, the link doesn't work anymore and/or the site itself has a backup)
def createLink(wr):
    if pd.isna(wr[7]) or wr[21] == 1:
        return ""
    else:
        if wr[21] == 2:
            return " - https://mkwrs.com/videos/" + wr[22]
        else:
            return " - " + wr[7]

#Simple display of time, player, country and link
def slashWR(dictID):
    wr = findWR(dictID)
    wr0 = findTiedWR(dictID)
    if wr0.empty:
        print(
            createTime(wr),"by",
            wr[1],"("+
            wr[6]+")"+
            createLink(wr)
            )
    #If the WR is tied:
    else:
        print(
            createTime(wr),"by",
            wr[1],"("+
            wr[6]+")"+
            createLink(wr),"and",
            wr0[1],"("+
            wr0[6]+")"+
            createLink(wr0)
            )


#More complex display with all the other info
#Choosing whether to write "day" or "days"
def createDuration(wr):
    if wr[14] == 1:
        return str(wr[14])+" day"
    else:
        return str(wr[14])+" days"

#Determining controls status
def createControls(wr):
    ctrlStatus = wr[20]
    if ctrlStatus == "GYRO":
        return "Yes"
    else:
        return "No"

#Adding the note if one is present
def createNote(wr, wr0):
    note = wr[20]
    if note == 0:
        return ""
    else:
        returnNote = "\n"
        if not wr0.empty:
            returnNote += "   "
        return returnNote + "Note:",note

#Printing the info
def slashWI(dictID):
    wr = findWR(dictID)
    wr0 = findTiedWR(dictID)
    if wr0.empty:
        print(
            createTime(wr),"by",
            wr[1],"("+
            wr[6]+")"+
            createLink(wr)+"\n"+
            "Date:",wr[2]+"\n"+
            "Duration:",createDuration(wr)+"\n"+
            "Splits:",createSplits(wr)+"\n"+
            "Mushrooms:",wr[9]+"\n"+
            "Coins:",wr[8]+"\n"+
            "Combo:",
                wr[15],"-",
                wr[10],"-",
                wr[11],"-",
                wr[13]+"\n"+
            "Gyro:",createControls(wr)+
            createNote(wr, wr0)
            )
    #If the WR is tied:
    else:
        print(
            createTime(wr),"by",
            wr[1],"("+
            wr[6]+")"+
            createLink(wr),"and",
            wr0[1],"("+
            wr0[6]+")"+
            createLink(wr0)+"\n"+
            wr[1]+":\n"+
                "   Date:",wr[2]+"\n"+
                "   Duration:",createDuration(wr)+"\n"+
                "   Splits:",createSplits(wr)+"\n"+
                "   Mushrooms:",wr[9]+"\n"+
                "   Coins:",wr[8]+"\n"+
                "   Combo:",
                    wr[15],"-",
                    wr[10],"-",
                    wr[11],"-",
                    wr[13]+"\n"+
                "   Gyro:",createControls(wr)+
                    createNote(wr, wr0)+"\n"+
            wr0[1]+":\n"+
                "   Date:",wr0[2]+"\n"+
                "   Duration:",createDuration(wr0)+"\n"+
                "   Splits:",createSplits(wr0)+"\n"+
                "   Mushrooms:",wr0[9]+"\n"+
                "   Coins:",wr0[8]+"\n"+
                "   Combo:",
                    wr0[15],"-",
                    wr0[10],"-",
                    wr0[11],"-",
                    wr0[13]+"\n"+
                "   Gyro:",createControls(wr)+
                    createNote(wr, wr0)
                )

#Ask for track abbreviation
def main():
    trackInput = input("Enter the track abbreviation:\n")
    trackInput = trackInput.upper()
    dictID = abbrevKey[trackInput]
    slashWR(dictID)
    slashWI(dictID)

main()
