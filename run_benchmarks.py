import subprocess
import shutil

def run_benchmark(benchmark, victim_cache=False, true_victim_cache=False, small_victim=False):
    command = ["./build/ECE565-X86/gem5.opt", "configs/spec/spec_victim_cache_config.py", "--cpu-type=X86MinorCPU", "-b", benchmark, "--caches", "--l2cache", "--enable-fast-forward"]

    if victim_cache:
        command.append("--enable-victim-cache")
    else:
        command.append("--disable-victim-cache")
    
    if true_victim_cache:
        command.append("--enable-true-victim-cache")
    else:
        command.append("--disable-true-victim-cache")

    if small_victim:
        command.append("--small-victim-cache")
    
    subprocess.run(command)

    outfile_victim = ""
    if victim_cache:
        if true_victim_cache:
            outfile_victim = "victim"
        else:
            outfile_victim = "mostly_excl"
    else:
        outfile_victim = "baseline"

    outfile_size = ""
    if victim_cache:
        outfile_size = "_16" if small_victim else "_64"

    outfile_name = f"logs/stats_{benchmark}_{outfile_victim}{outfile_size}.txt"

    shutil.copy2("m5out/stats.txt", outfile_name)

benchmarks = ["lbm_s", "mcf_s", "bwaves_s", "exchange2_s", "nab_s"]
configurations = ["baseline", "mostly_excl", "victim", "small_mostly_excl", "small_victim"]

skip = [("lbm_s", "baseline"), ("lbm_s", "mostly_excl"), ("lbm_s", "victim")]

def main():
    for benchmark in benchmarks:
        for config in configurations:

            if (benchmark, config) in skip:
                continue

            if config == "baseline":
                run_benchmark(benchmark, victim_cache=False, true_victim_cache=False, small_victim=False)
            elif config == "mostly_excl":
                run_benchmark(benchmark, victim_cache=True, true_victim_cache=False, small_victim=False)
            elif config == "victim":
                run_benchmark(benchmark, victim_cache=True, true_victim_cache=True, small_victim=False)
            elif config == "small_mostly_excl":
                run_benchmark(benchmark, victim_cache=True, true_victim_cache=False, small_victim=True)
            elif config == "small_victim":
                run_benchmark(benchmark, victim_cache=True, true_victim_cache=True, small_victim=True)

if __name__ == "__main__":
    main()