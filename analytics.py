import statistics

def daily_return(daily_price,days_length):
  daily_ret_list = []
  for i in range(days_length-1):
   daily_ret =  ((daily_price.iloc[i+1])-daily_price.iloc[i])/daily_price.iloc[i]
   daily_ret_list.append(round(float(daily_ret),4))

  return daily_ret_list

def cumulative_return(price):
 cumul_ret = (price.iloc[-1]-price.iloc[0])/price.iloc[0]
 return cumul_ret

def volatility(daily_return_list):
 volatility = statistics.stdev(daily_return_list)
 return volatility

def twenty_day_moving_average(daily_price,days_length):
 twenty_day_average_list = []
 for i in range(days_length-1):
  if i >= 19:
   last_20_days = list(range(i-19,i))
   sum_day=0
   for j in last_20_days:
    sum_day +=daily_price.iloc[j]
  
   twenty_day_average_list.append(round(float((sum_day + daily_price.iloc[i])/20), 4))
 
 return twenty_day_average_list  
  
 

 