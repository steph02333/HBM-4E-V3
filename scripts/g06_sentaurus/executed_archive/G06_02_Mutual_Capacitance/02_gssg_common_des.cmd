Device GSSG {

  Electrode {
    { Name="A" Voltage=0.0 Workfunction=4.65 }
    { Name="B" Voltage=0.0 Workfunction=4.65 }
    { Name="G1" Voltage=0.0 Workfunction=4.65 }
    { Name="G2" Voltage=0.0 Workfunction=4.65 }
    { Name="substrate" Voltage=0.0 }
  }

  File {
    Grid="gssg_msh.tdr"
    Current="gssg_common"
    Plot="gssg_fields"
  }

  Physics {
    AreaFactor=37.677
    Temperature=300
    Fermi
    Mobility(DopingDependence)
    Recombination(SRH)
  }

  Plot {
    Potential
    ElectricField/Vector
    eDensity
    hDensity
    Doping
    SpaceCharge
    eMobility
    hMobility
  }
}

File {
  Output="gssg_common"
  ACextract="gssg_common_ac"
}

Math {
  Extrapolate
  RelErrControl
  Digits=5
  Iterations=30
  NumberOfThreads=4
  Method=Blocked
  SubMethod=ParDiSo
}

System {
  GSSG C (
    "A"=1
    "B"=2
    "G1"=0
    "G2"=0
    "substrate"=0
  )

  Vsource_pset Va (1 0) {dc=0}
  Vsource_pset Vb (2 0) {dc=0}
}

Solve {

  NewCurrentFile="init_"

  Coupled(Iterations=100) {
    Poisson
  }

  Coupled(Iterations=100) {
    Poisson Electron Hole
  }

  Plot(FilePrefix="gssg_equilibrium")

  NewCurrentFile="sweep_"

  Quasistationary(
    InitialStep=0.0833333333
    MaxStep=0.0833333333
    MinStep=1e-7

    Goal {Parameter=Va.dc Value=1.2}
    Goal {Parameter=Vb.dc Value=1.2}

  ) {

    ACCoupled(
      StartFrequency=1e9
      EndFrequency=1e9
      NumberOfPoints=1
      Node(1 2)
      Exclude(Va Vb)
    ) {
      Poisson Electron Hole
    }

  }

  Plot(FilePrefix="gssg_common_1p2V")
}
