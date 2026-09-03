import math
import os

stradius_cm=[445.0,526.0, 635.0,730.0]
outpath=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","interface","ZtoEtaLUT.h")
zshift=3 #determines the number of values in each stations LUT. curretnly 
          # i set this to divide z by 8 since eta does not need the same precision provided by z (16b)
z_lsb=1500.0/(1<<16)
eta_lsb=2*math.pi/(1<<13) #output precision of the eta LUT can be tuned by adjusting the 13b. 
                          # currently im setting the LSB to be for 13b (should be max possible for eta)
nbins=(1<<(16-1))>>zshift

def eta_counts(index, radius):
    z=((index<<zshift)+(1<<zshift>>1))*z_lsb
    theta=math.atan2(radius,z)
    return int(round(-math.log(math.tan(theta/2))/eta_lsb))

rows=[]
for i in stradius_cm:
    row=[]
    for j in range(nbins):
        row.append(eta_counts(j,i))
    rows.append(row)

with open(outpath, "w") as f:
    f.write("#ifndef PHASE2L1GMT_ZTOETALUT\n")
    f.write("#define PHASE2L1GMT_ZTOETALUT\n\n")
    f.write('#include "DataFormats/L1TMuonPhase2/interface/Constants.h"\n\n')
    f.write("namespace Phase2L1GMT {\n\n")
    f.write(f"  const int zToEtaShift = {zshift};\n")
    f.write(f"  const int zToEtaBins = {nbins};\n\n")
    f.write(f"  const ap_uint<BITSETA - 1> zToEtaLUT[{len(rows)}][zToEtaBins] = {{\n")
    for st, row in enumerate(rows):
        f.write("      {" + ",".join(str(v) for v in row) + "}")
        f.write(",\n" if st < len(rows) - 1 else "};\n")
    f.write("\n}  // namespace Phase2L1GMT\n\n#endif\n")

