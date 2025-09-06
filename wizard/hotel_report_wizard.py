# -*- coding: utf-8 -*-
from odoo import models, fields, api

class HotelReportWizard(models.TransientModel):

    _name = "hotel.report.wizard"
    _description = "Hotel Booking Report Wizard"

    start_date = fields.Date(string="Start Date", required=True, store=True)
    end_date = fields.Date(string="End Date", required=True, store=True)



    
    def action_print_report(self):
        data = {
            'start_date': self.start_date,
            'end_date': self.end_date,
            'booking_ids': self._get_booking_data(),
        }
        print("data is ************************8",data['booking_ids'])
        for i in data['booking_ids']:
            print(i,'This is booking id *************8')
        # return self.env.ref('hotel_management_system.report_hotel_booking_deatil').report_action(self, data=data)
        print(self.start_date, "and ", self.end_date)
        # return self.env.ref(
        #     "hotel_management_system.report_hotel_booking_detail"
        # ).report_action(self, data=data)
        return self.env.ref('hotel_management_system.report_hotel_booking_detail').report_action(self, data=data)

    def _get_booking_data(self):

        bookings = self.env['hotel.booking'].search([
            ('date_order', '>=', self.start_date),
            ('date_order', '<=', self.end_date),
        ]) #  မှန် 
        # for i in bookings:
        #     print(i.name, i.id, i.customer_name,'*********************')
        # return bookings.ids

        # J = []
        # for i in range(2,9):
        #     J.append(i)


        booking_data = []  # qweb render template  လုပ်မယ်ဆိုရင်  အမြဲတမ်း list  data ဖြစ်ရမယ်။
        # booking data ကို dictionary အဖြစ် ထည့်သွင်းမယ်။
        for booking in bookings:
            booking_data.append({
                'id': booking.id,
                'name': booking.name,
                'customer_name': booking.customer_name.name,
            })


            # [
            # {'id': 12, 'name': 'Book/00006', 'customer_name': 'Customer E'},
            #   {'id': 11, 'name': 'Book/00005', 'customer_name': 'Customer Y E'},
            #     {'id': 9, 'name': 'Book/00003', 'customer_name': 'Customer B'}
            # ]
        
        print(booking_data,'###########################')
        return booking_data  # xml line [name]