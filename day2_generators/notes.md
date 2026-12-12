prediction: i think generators are about generating code in the use case when a exixsting function fails due to unforeseen 
variables at play.
correction: generators are like range where we are taking in something adding something to it and outputting something new.

Faliure modes 

1. why was it invented 
To produce values lazily one at a time, letting you iterate over massive or infinite data streams without 
loading everything into memory at once.
2. what assumptions it quietly makes 
It assumes you only need to pass through the data once, sequentially, and do not need random access or to know the 
total length upfront.
3. where does it fail silently 
Once exhausted, iterating over a generator again yields nothing (returning empty results without raising an error), 
and unconsumed generators never execute their internal logic or side effects.
4. what can replace it when it breaks?
Convert it to a list/tuple when you need multiple passes or indexing, use itertools.tee to split a stream into 
independent iterators, or switch to async generators when dealing with I/O-bound concurrency.

Predictions on the working of the code 

1. when ussing the generator to build a list it takes more compute resource as it stores everyting in memory but not using 
list can save us space in memory and making compute faster.

2. lines = read_lines('big.txt') and print(lines): what does it print? Does the function body run yet? i think it will give some random output 
based on the generetd file big.txt 
i was wrong it dont give an output yet 

3. print(next(lines)) three times: which lines do you get? it will print all the line  , i was right here 

4. Break it: loop over the same generator twice. i think it will crash 
i was wrong it prints the output in the first loop but doest print anything in the second loop