#An implementation of the MK8U WR info command using user input. Thanks to Jimmy for helping me with this.
import pandas as pd

#The below variable was adapted from Jimmy's WRless parts script
wr_data = pd.read_csv(
    "https://mkwrs.com/data/mk8_wrs.csv", encoding='utf-8',
    names=['wr_id', 'player', 'date', 'track', 'time',
           'track_id', 'country', 'link', 'coins', 'shrooms',
           'vehicle', 'tire', 'is_current', 'glider', 'duration',
           'character', 'lap1', 'lap2', 'lap3', 'pre_release',
           'controls', 'lap4', 'lap5', 'lap6', 'lap7',
           'note', 'video_status', 'backup_video'],
    header=None
)
wr_data = wr_data.sort_values(by=['wr_id'])

#Dictionary of track abbreviations
abbrevKey = {
  "MKS":  1,"WP":  2,"SSC":   3,"TR":   4,
  "MC":   5,"TH":  6,"TM":    7,"SGF":  8,
  "SA":   9,"DS":  10,"Ed":  11,"MW":  12,
  "CC":  13,"BDD": 14,"BC":  15,"RR":  16,
  "RMMM":17,"RMC": 18,"RCCB":19,"RTT": 20,
  "RDDD":21,"RDP3":22,"RRRY":23,"RDKJ":24,
  "RWS": 25,"RSL": 26,"RMP": 27,"RYV": 28,
  "RTTC":29,"RPPS":30,"RGV": 31,"RRRD":32,
  "DYC": 33,"DEA": 34,"DDD": 35,"DMC": 36,
  "DWGM":37,"DRR": 38,"DIIO":39,"DHC": 40,
  "DBP": 41,"DCL": 42,"DWW": 43,"DAC": 44,
  "DNBC":45,"DRIR":46,"DSBS":47,"DBB": 48,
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
    if pd.isna(wr[7]) or wr[26] == 1:
        return ""
    else:
        if wr[26] == 2:
            return " - https://mkwrs.com/videos/" + wr[27]
        else:
            return " - " + wr[7]

#Simple display of time, player, country and link
def slashWR(dictID, ccInput):
    wr = findWR(dictID, ccInput)
    wr0 = findTiedWR(dictID, ccInput)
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

#Creating variables for splits first because dBP exists for some reason
def createSplits(wr):
    splits = wr[16]+" - "+wr[17]+" - "+wr[18]
    if wr[5] == 41:
        splits += " - "+wr[21]+" - "+wr[22]+" - "+wr[23]+" - "+wr[24]
    return splits

#Determining controls status
def createControls(wr):
    ctrlStatus = wr[20]
    if ctrlStatus == 2:
        return "Wii Remote DPad used (Advantage)"
    elif ctrlStatus == 1:
        return "Tilt Controls predominantly used"
    else:
        return "Control Stick used (Non-Advantage)"

#Adding the note if one is present
def createNote(wr, wr0):
    note = wr[25]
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
            "Controls:",createControls(wr)+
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
                "   Controls:",createControls(wr)+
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
                "   Controls:",createControls(wr)+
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
