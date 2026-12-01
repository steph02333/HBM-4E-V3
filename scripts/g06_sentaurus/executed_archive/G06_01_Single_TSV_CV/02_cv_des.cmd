Device TSV {

  Electrode {
    { Name="tsv" Voltage=0.0 Workfunction=4.65 }
    { Name="substrate" Voltage=0.0 }
  }

  File {
    Grid="tsv_single_msh.tdr"
    Current="tsv_cv"
    Plot="tsv_fields"
  }

  Physics {
    Temperature=300
    Fermi

    Mobility(
      DopingDependence
    )

    Recombination(
      SRH
    )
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
  Output="tsv_cv"
  ACextract="tsv_ac"
}

Math {
  Cylindrical(yAxis=0)
  Extrapolate
  RelErrControl
  Digits=5
  Iterations=30
  NumberOfThreads=4
  Method=Blocked
  SubMethod=ParDiSo
}

System {
  TSV C ("tsv"=1 "substrate"=0)
  Vsource_pset Vg (1 0) {dc=0}
}

Solve {

  NewCurrentFile="init_"

  Coupled(Iterations=100) {
    Poisson
  }

  Coupled(Iterations=100) {
    Poisson Electron Hole
  }

  Plot(FilePrefix="state_equilibrium")

  Quasistationary(
    InitialStep=0.01
    MaxStep=0.05
    MinStep=1e-7
    Goal {Parameter=Vg.dc Value=-5.0}
  ) {
    Coupled {
      Poisson Electron Hole
    }
  }

  Plot(FilePrefix="state_negative5V")

  NewCurrentFile="sweep_"

  Quasistationary(
    InitialStep=0.005
    MaxStep=0.01
    MinStep=1e-7
    Goal {Parameter=Vg.dc Value=5.0}
  ) {

    ACCoupled(
      StartFrequency=1e6
      EndFrequency=1e9
      NumberOfPoints=2
      Decade
      Node(1)
      Exclude(Vg)
    ) {
      Poisson Electron Hole
    }

  }

  Plot(FilePrefix="state_positive5V")
}
