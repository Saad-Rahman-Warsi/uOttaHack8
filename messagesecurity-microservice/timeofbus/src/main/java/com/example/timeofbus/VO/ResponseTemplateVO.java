package com.example.timeofbus.VO;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class ResponseTemplateVO {
    public List<CommunicateWithOCResponse> times;

    /*public void setTimes(List<CommunicateWithOCResponse> times) {
        this.times = times;
    }*/
}
