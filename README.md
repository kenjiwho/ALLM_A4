# The readme:
The report is in [course/answer_template.md](./course/answer_template.md) 

run settings can be changed in .env

Log files are in log/

The run folders are in simulation/

The new planning prompt is in simulation_server/llm/openai/v5/task_decomp_v3/prompt.txt


# Matching folder names to exercises
For exercise 1, we use base_cafe_spiral_mean_innate, base_cafe_spiral_mean_learned, base_cafe_spiral_mean_both, corresponding to version 1, 2 and 3 respectively.

For exercise 2, we use base_cafe_spiral_mean_both and base_cafe_spiral_mean_both_small.

For exercise 3, we use base_cafe_spiral_3_negative, base_cafe_spiral_3_negative_2, base_cafe_spiral_3_negative_3, as runs with the negativity bias. The control is base_cafe_spiral_mean_both.

For exercise 4, we use base_cafe_spiral_4 with the new planning prompt, base_cafe_spiral_mean_both is the control.



# Running the analysis files.
Use the following command to run an analysis python file, for example:
```
uv run count_validation_failures.py
```

The analysis code: count_json_validation_failures.py, plot_valence.py, ass3_plot_base_negative.py, ass3_print_runs.py, plot_valence_4.py.



# Running the simulation
To run the simulation type the following in the terminal:
```
go run ./simulation_server
```
